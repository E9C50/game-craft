"""Material metadata, actual GLB layouts, unsupported inputs and estimate uncertainty."""
import base64
import json
import math
import struct
import unittest

from test_tools import SK, load

mat = load('material_audit', 'art')
TILE = SK / 'game-art' / 'examples' / 'tile.gltf'


class MaterialTests(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(TILE.read_text('utf8'))
        self.m = self.doc['materials'][0]
        self.pbr = self.m['pbrMetallicRoughness']
        self.prim = self.doc['meshes'][0]['primitives'][0]
        self.attrs = self.prim['attributes']
        self.image = self.doc['images'][0]

    def check(self, **kwargs):
        return mat.audit(self.doc, **kwargs)

    def test_tile_channels_dimensions_and_storage(self):
        data = self.check(mips=True)
        self.assertTrue(data['pass'])
        self.assertEqual([i['size_px'] for i in data['images']], [[8, 4], [4, 4], [4, 4]])
        self.assertEqual(data['images'][1]['slots'], ['metallicRoughnessTexture', 'occlusionTexture'])
        self.assertEqual([i['estimated_bytes'] for i in data['images']], [172, 84, 84])
        self.assertEqual(data['estimate']['known_image_bytes'], 340)
        slots = data['materials'][0]['textures']
        self.assertEqual(len(slots), 4)
        self.assertEqual([s['transfer'] for s in slots], ['sRGB', 'linear', 'linear', 'linear'])
        self.assertEqual(slots[1]['channels'], 'G roughness, B metallic')
        self.assertTrue(slots[2]['channels'].startswith('R '))
        self.assertEqual(data['primitives'][0]['review'], [])

    def test_mips_round_each_level_and_budget_equality(self):
        for fmt, expected in [('4x4-8', 88), ('4x4-16', 176), ('rgba8', 340)]:
            result = self.check(fmt=fmt, mips=True, max_mib=expected/1048576)
            self.assertTrue(result['pass'])
            self.assertEqual(result['estimate']['known_image_bytes'], expected)
            self.assertFalse(self.check(fmt=fmt, mips=True, max_mib=(expected-1)/1048576)['pass'])

    def test_external_images_do_not_trigger_reads(self):
        self.image['uri'] = 'https://example.invalid/absent.png'
        r = self.check(max_mib=8)
        self.assertIsNone(r['pass'])
        self.assertIsNone(r['estimate']['budget_pass'])
        self.assertEqual(r['estimate']['unknown_image_indices'], [0])
        self.assertEqual(r['images'][0]['source'], 'unread_external')
        self.assertFalse(self.check(max_mib=0)['pass'])
        self.image['uri'] = '../absent.png'
        r = self.check(max_mib=8, sizes={0: [2048, 1024]})
        self.assertFalse(r['pass'])
        self.assertEqual(r['estimate']['known_image_bytes'], 8*1048576 + 128)
        self.assertEqual(r['images'][0]['source'], 'supplied_dimensions')
        with self.assertRaises(ValueError):
            self.check(sizes={1: [1, 1]})

    def test_default_material(self):
        del self.prim['material']
        data = self.check(max_mib=0)
        self.assertTrue(data['pass'])
        self.assertEqual(data['materials'][0]['metallic'], 1)
        self.assertIn('fully_metallic_confirm_intent', data['primitives'][0]['review'])
        self.assertEqual(data['images'], [])

    def test_duplicate_bindings_not_double_counted(self):
        self.doc['meshes'] *= 2
        data = self.check()
        self.assertEqual(len(data['materials']), 1)
        self.assertEqual(len(data['primitives']), 2)
        self.assertEqual(data['estimate']['known_image_bytes'], 256)

    def test_color_and_data_views(self):
        self.doc['textures'][2]['source'] = 0
        result = self.check(mips=True)
        self.assertTrue(result['pass'])
        self.assertIn('check_separate_color_and_data_views', result['images'][0]['review'])
        self.assertEqual(result['estimate']['known_image_bytes'], 256)
        self.assertEqual(result['estimate']['known_bytes_if_separate_transfers'], 428)

    def test_invalid_texture_set_or_accessor(self):
        self.m['normalTexture']['texCoord'] = 2
        a = self.check()
        self.assertFalse(a['pass'])
        self.assertEqual(a['primitives'][0]['errors'], ['missing_TEXCOORD_2'])
        self.attrs['TEXCOORD_2'] = 0
        self.assertEqual(self.check()['primitives'][0]['errors'], ['invalid_TEXCOORD_2'])
        self.attrs['TEXCOORD_2'] = 3
        self.assertTrue(self.check()['pass'])
        self.doc['accessors'][3].update(componentType=5123, normalized=True)
        self.assertTrue(self.check()['pass'])
        self.doc['accessors'][3]['count'] = 7
        self.assertFalse(self.check()['bindings_pass'])

    def test_tangents_and_flat_normal_reviews(self):
        del self.attrs['NORMAL']
        result = self.check()
        self.assertTrue(result['pass'])
        reviews = result['primitives'][0]['review']
        for name in ['flat_normals_required', 'provided_tangents_ignored', 'verify_generated_tangent_basis']:
            self.assertIn(name, reviews)
        self.attrs['NORMAL'] = 1
        del self.attrs['TANGENT']
        self.assertEqual(self.check()['primitives'][0]['review'], ['verify_generated_tangent_basis'])

    def test_effectively_disabled_maps_and_transparency(self):
        self.m.update(doubleSided=True, alphaMode='BLEND', emissiveTexture={'index': 0})
        self.m['occlusionTexture']['strength'] = 0
        self.m['normalTexture']['scale'] = 0
        reviews = self.check()['primitives'][0]['review']
        self.assertEqual(len(reviews), 5)
        self.m.update(alphaMode='MASK', alphaCutoff=.55)
        self.pbr['baseColorFactor'] = [.1, .2, .3, .5]
        self.assertIn('alpha_factor_below_cutoff', self.check()['primitives'][0]['review'])
        self.m.update(alphaMode='OPAQUE')
        self.assertIn('alpha_ignored_in_opaque_mode', self.check()['primitives'][0]['review'])

    def test_texture_transform_fallback_versus_required(self):
        info = self.pbr['baseColorTexture']
        info.update(texCoord=1, extensions={mat.TRANSFORM: {'texCoord': 0, 'scale': [-1, 1]}})
        self.assertEqual(self.check()['primitives'][0]['errors'], ['missing_TEXCOORD_1'])
        self.doc['extensionsRequired'] = [mat.TRANSFORM]
        doc, binary = mat.parse(json.dumps(self.doc).encode(), (mat.TRANSFORM,))
        self.assertTrue(mat.audit(doc, binary)['pass'])
        with self.assertRaises(ValueError):
            mat.parse(json.dumps(self.doc).encode())

    def test_rejects_optional_extension_with_different_semantics(self):
        self.m['extensions'] = {'KHR_materials_unlit': {}}
        with self.assertRaises(ValueError):
            self.check()

    def test_bad_numbers_and_references(self):
        for target, key, value in [(self.pbr, 'metallicFactor', -1), (self.pbr, 'roughnessFactor', 2),
                                   (self.m, 'alphaMode', 'COVER'), (self.m, 'doubleSided', 1),
                                   (self.pbr, 'baseColorFactor', [1, True, 1, 1]),
                                   (self.m, 'emissiveFactor', [1, 0, math.inf]),
                                   (self.prim, 'material', -1), (self.m, 'normalTexture', {'index': True}),
                                   (self.m, 'normalTexture', {'index': 5}),
                                   (self.m, 'normalTexture', {'index': 0, 'texCoord': -1}),
                                   (self.image, 'mimeType', 'image/webp')]:
            old = target.copy()
            target[key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                self.check()
            target.clear()
            target.update(old)

    def test_jpeg_frame_after_metadata(self):
        header = b'\xff\xd8\xff\xe0\x00\x04ab\xff\xc2\x00\x0b\x08\x02\x00\x04\x00\x01\x01\x11\x00'
        self.image['uri'] = 'data:image/jpeg;base64,' + base64.b64encode(header).decode()
        self.assertEqual(self.check()['images'][0]['size_px'], [1024, 512])
        self.image['mimeType'] = 'image/png'
        with self.assertRaises(ValueError):
            self.check()
        for n in range(len(header)):
            with self.assertRaises(ValueError):
                mat.dimensions(header[:n], 'image/jpeg')

    def test_glb_with_dedicated_buffer_view(self):
        buf = self.doc['buffers'][0]
        raw = base64.b64decode(buf.pop('uri').split(',')[1])
        img = base64.b64decode(self.image.pop('uri').split(',')[1])
        self.image.update(mimeType='image/png', bufferView=len(self.doc['bufferViews']))
        self.doc['bufferViews'].append({'buffer': 0, 'byteLength': len(img), 'byteOffset': len(raw)})
        raw += img
        buf['byteLength'] = len(raw)
        def chunk(key, data, pad):
            data += pad*(-len(data) % 4)
            return struct.pack('<I4s', len(data), key) + data
        chunks = chunk(b'JSON', json.dumps(self.doc).encode(), b' ') + chunk(b'BIN\0', raw, b'\0')
        blob = struct.pack('<4sII', b'glTF', 2, len(chunks)+12) + chunks
        result = mat.audit(*mat.parse(blob))
        self.assertEqual(result['images'][0]['size_px'], [8, 4])
        buf['uri'] = 'outside.bin'
        self.assertIsNone(self.check()['images'][0]['size_px'])
        self.doc['bufferViews'][-1]['byteLength'] += 1
        with self.assertRaises(ValueError):
            self.check()

    def test_invalid_png(self):
        self.image['uri'] = 'data:image/png;base64,AA=='
        with self.assertRaises(ValueError):
            self.check()
