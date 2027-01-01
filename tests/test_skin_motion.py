"""Validate sampled skinning against independent geometric answers and malformed exports."""
import base64
import copy
import json
import math
import struct
import unittest

from test_tools import SK, load

motion = load('skin_motion', 'art')
STRIP = SK / 'game-art' / 'examples' / 'strip.gltf'


class SkinMotion(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(STRIP.read_text('utf8'))
        self.data = bytearray(base64.b64decode(self.doc['buffers'][0]['uri'].split(',')[1]))
        self.anim = self.doc['animations'][0]
        self.nodes = self.doc['nodes']

    def check(self, **args):
        return motion.audit(self.doc, [self.data], **{'keep': 1, 'hz': 4, **args})

    def track(self, kind, rows):
        self.anim['channels'][0]['target']['path'] = kind
        self.doc['accessors'][6]['type'] = 'VEC3'
        for i, values in enumerate(rows):
            struct.pack_into('<3f', self.data, 272 + 12*i, *values)

    def test_expected_bend_curve_and_limit(self):
        result = motion.inspect_file(STRIP, keep=1, hz=60, max_mm=15)
        self.assertFalse(result['pass'])
        self.assertEqual(result['pruned_vertices'], 2)
        self.assertEqual(result['over_limit_vertices'], 2)
        self.assertEqual(result['samples'], 61)
        self.assertEqual(result['peak']['vertex'], 2)
        self.assertEqual(result['peak']['seconds'], .5)
        self.assertEqual(result['peak']['kept_joint_indices'], [0])
        self.assertEqual(result['first_over_limit']['seconds'], 14/60)
        self.assertEqual(result['first_over_limit']['vertex'], 2)
        self.assertAlmostEqual(result['peak']['full_mm'][0], -116.65942, places=4)
        self.assertAlmostEqual(result['peak']['full_mm'][1], 468.87255, places=4)
        self.assertEqual(result['peak']['pruned_mm'], [-125, 500, 0])
        for f in result['frames']:
            angle = 60 * min(f['seconds'], 1-f['seconds'])
            self.assertAlmostEqual(f['peak_mm'], 250*127/255*math.sin(math.radians(angle)/2), places=5)

    def test_equal_limit_and_unrated(self):
        result = self.check()
        self.assertIsNone(result['pass'])
        self.assertIsNone(result['over_limit_vertices'])
        self.assertTrue(self.check(max_mm=result['peak_mm'])['pass'])
        self.assertFalse(self.check(max_mm=result['peak_mm']-.001)['pass'])

    def test_no_pruning_and_default_pose(self):
        a = self.check(keep=2, max_mm=0)
        self.assertTrue(a['pass'])
        self.assertEqual(a['peak_mm'], 0)
        self.assertIsNone(a['peak'])
        del self.doc['animations']
        r = self.check(rest=True, max_mm=0)
        self.assertTrue(r['pass'])
        self.assertEqual((r['samples'], r['animation'], r['pruned_vertices']), (1, None, 2))

    def test_slerp_negative_dot(self):
        expected = self.check(hz=16)
        struct.pack_into('<4f', self.data, 288, *[-v for v in struct.unpack_from('<4f', self.data, 288)])
        self.assertEqual(self.check(hz=16), expected)
        self.assertEqual(motion.slerp((0, 0, 0, 1), (0, 0, 0, -1), .5), (0, 0, 0, 1))

    def test_linear_translation_and_ignoring_mesh_transform(self):
        self.nodes[2].update(translation=[2, 0, -9], scale=[8, 3, 4])
        self.track('translation', [(0, .5, 0), (.125, .5, .125), (0, .5, 0)])
        r = self.check(max_mm=10)
        self.assertAlmostEqual(r['peak_mm'], 125*math.sqrt(2)*127/255)
        self.assertAlmostEqual(r['frames'][1]['peak_mm'], r['peak_mm']/2)
        self.assertEqual(r['first_over_limit']['seconds'], .25)

    def test_intervening_ancestor_and_nonuniform_scale(self):
        self.nodes.append({'children': [0], 'matrix': [2, 0, 0, 0, 0, 3, 0, 0, 0, 0, 4, 0, 1, 2, 3, 1]})
        self.track('scale', [(1, 1, 1), (2, 1, 1), (1, 1, 1)])
        r = self.check()
        self.assertAlmostEqual(r['peak_mm'], 2*125*127/255)
        self.assertAlmostEqual(r['peak']['pruned_mm'][0], 750)
        self.assertAlmostEqual(r['peak']['pruned_mm'][1], 3500)

    def test_step_holds_and_exact_keys_off_grid(self):
        self.anim['samplers'][0]['interpolation'] = 'STEP'
        struct.pack_into('<3f', self.data, 260, .125, .375, .875)
        f = self.check()['frames']
        self.assertEqual([row['seconds'] for row in f], [0, .125, .25, .375, .5, .75, .875])
        self.assertEqual([row['peak_mm'] > 30 for row in f], [False]*3 + [True]*3 + [False])

    def test_implicit_identity_binds(self):
        del self.doc['skins'][0]['inverseBindMatrices']
        self.assertAlmostEqual(self.check(rest=True)['peak_mm'], 500*127/255)

    def test_stable_ties_and_renormalization(self):
        # Slot 1 comes first here, so an equal-weight cut keeps the translated joint.
        palette = [motion.IDENTITY, motion.trs((.2, 0, 0), (0, 0, 0, 1), (1, 1, 1))]
        rows = [(1, .5), (0, .5)]
        err, full, kept = motion.displacement(palette, (0, 0, 0), rows, 1)
        self.assertAlmostEqual(err, 100)
        self.assertEqual((full[0], kept[0]), (100, 200))

    def test_second_instance_and_animation_need_explicit_selection(self):
        self.nodes.append(copy.deepcopy(self.nodes[2]))
        with self.assertRaises(ValueError):
            self.check()
        self.doc['animations'].append(copy.deepcopy(self.anim))
        with self.assertRaises(ValueError):
            self.check(node=2)
        self.assertEqual(self.check(node=3, clip=1)['node'], 3)

    def test_broken_tree(self):
        for i, children in [(0, [1, 1]), (1, [0]), (2, [1]), (0, [3]), (0, [2])]:
            nodes = copy.deepcopy(self.nodes)
            nodes[i]['children'] = children
            with self.subTest(i=i, children=children), self.assertRaises(ValueError):
                motion.hierarchy(dict(self.doc, nodes=nodes), self.doc['skins'][0])

    def test_bad_keys_positions_and_weights(self):
        for offset, value in [(0, math.nan), (144, 1), (260, -1), (264, 0), (264, 1),
                              (264, math.inf), (284, .5), (288, math.nan)]:
            data = bytearray(self.data)
            struct.pack_into('<f', data, offset, value)
            with self.subTest(offset=offset), self.assertRaises(ValueError):
                motion.audit(self.doc, [data], 1)
        self.data[76] = 0
        with self.assertRaisesRegex(ValueError, 'repair weights'):
            self.check()

    def test_malformed_accessors(self):
        for i, change in [(0, {'type': 'VEC4'}), (4, {'count': 1}), (5, {'byteOffset': 2}),
                          (6, {'count': 2}), (4, {'sparse': {}}), (6, {'normalized': True})]:
            doc = copy.deepcopy(self.doc)
            doc['accessors'][i].update(change)
            with self.subTest(change=change), self.assertRaises(ValueError):
                motion.audit(doc, [self.data], 1)

    def test_unsupported_or_ambiguous_tracks(self):
        self.anim['samplers'][0]['interpolation'] = 'CUBICSPLINE'
        with self.assertRaises(ValueError):
            self.check()
        self.anim['samplers'][0]['interpolation'] = 'LINEAR'
        self.anim['channels'].append(self.anim['channels'][0])
        with self.assertRaises(ValueError):
            self.check()
        self.anim['channels'].pop()
        self.doc['meshes'][0]['primitives'][0]['targets'] = [{}]
        with self.assertRaises(ValueError):
            self.check()

    def test_bounds_and_incompatible_options(self):
        for opts in [dict(hz=0), dict(keep=True), dict(keep=401), dict(node=0), dict(max_mm=-.1),
                     dict(clip=0, rest=True), dict(max_mm=math.nan), dict(primitive=-1)]:
            with self.subTest(opts=opts), self.assertRaises(ValueError):
                self.check(**opts)
        struct.pack_into('<f', self.data, 268, 1_000_000)
        with self.assertRaises(ValueError):
            self.check()

    def test_interleaved_position_offset(self):
        pos = b''.join(b'abcd' + self.data[i:i+12] for i in range(0, 72, 12))
        self.doc['bufferViews'][0].update(byteOffset=len(self.data), byteStride=16, byteLength=len(pos))
        self.doc['accessors'][0]['byteOffset'] = 4
        self.data.extend(pos)
        self.assertAlmostEqual(self.check()['peak_mm'], 32.22551, places=4)
