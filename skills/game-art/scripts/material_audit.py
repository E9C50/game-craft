"""Inspect glTF material wiring and estimate texture storage without resolving any URI."""
import argparse
import base64
import json
import math
from pathlib import Path
import re
import struct
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from art_budget import texture
from skin_audit import MAX_BYTES, parse, read_file, record, table, uint, PREFIXES

TRANSFORM = 'KHR_texture_transform'
SLOTS = {
    'baseColorTexture': ('sRGB', 'RGB base color, linear A coverage'),
    'metallicRoughnessTexture': ('linear', 'G roughness, B metallic'),
    'occlusionTexture': ('linear', 'R occlusion'),
    'normalTexture': ('linear', 'RGB tangent normal, +Y'),
    'emissiveTexture': ('sRGB', 'RGB emissive'),
}
MIMES = ('image/png', 'image/jpeg')


def obj(value, name, allow_extensions=False):
    if not isinstance(value, dict) or ('extensions' in value and not allow_extensions):
        raise ValueError(f'expected a core {name} object without extensions')
    return value


def number(x, name, low=0, high=1):
    if type(x) not in (int, float) or not math.isfinite(x) or not low <= x <= high:
        raise ValueError(f'invalid {name}, use a finite number in [{low},{high}]')
    return x


def vec(seq, n, name, limit=True):
    if not isinstance(seq, list) or len(seq) != n:
        raise ValueError(f'expected {n} components for {name}')
    return [number(v, name) if limit else number(v, name, -math.inf, math.inf) for v in seq]


def dimensions(data, mime):
    """Read only header metadata. A plausible header cannot prove a decodable image."""
    if mime == 'image/png':
        if len(data) >= 33 and data[:16] == b'\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR':
            w, h = struct.unpack_from('>II', data, 16)
            return [uint(w, 'PNG width', 1, 2**31-1), uint(h, 'PNG height', 1, 2**31-1)]
        raise ValueError('missing or truncated PNG header')
    if mime != 'image/jpeg' or data[:2] != b'\xff\xd8':
        raise ValueError('expected an embedded core PNG or JPEG')
    i = 2
    while i < len(data) and data[i] == 255:
        while i < len(data) and data[i] == 255:
            i += 1
        if i+3 > len(data) or data[i] in (0xD9, 0xDA):
            break
        code = data[i]
        i += 1
        length = struct.unpack_from('>H', data, i)[0]
        if length < 2 or i+length > len(data):
            break
        if code in (0xC0, 0xC1, 0xC2) and length >= 8:
            h, w = struct.unpack_from('>HH', data, i+3)
            return [uint(w, 'JPEG width', 1), uint(h, 'JPEG height', 1)]
        i += length
    raise ValueError('missing or unsupported JPEG frame header')


class Images:
    def __init__(self, doc, binary, overrides):
        self.doc, self.binary = doc, binary
        self.overrides = dict(overrides)
        self.blobs, self.images = {}, {}
        self.remaining = MAX_BYTES

    def embedded_view(self, index):
        info = obj(record(self.doc, 'bufferViews', index), 'image bufferView')
        if 'byteStride' in info or 'target' in info:
            raise ValueError('use a dedicated tightly packed image bufferView')
        i = info.get('buffer')
        buf = obj(record(self.doc, 'buffers', i), 'buffer')
        size = uint(buf.get('byteLength'), 'buffer size', 1, MAX_BYTES)
        start = uint(info.get('byteOffset', 0), 'image offset')
        n = uint(info.get('byteLength'), 'image length', 1)
        if start+n > size:
            raise ValueError('image falls outside its declared buffer')
        if i not in self.blobs:
            uri = buf.get('uri')
            if i == 0 and self.binary is not None:
                if 'uri' in buf or not size <= len(self.binary) <= size+3 or any(self.binary[size:]):
                    raise ValueError('invalid GLB image buffer or padding')
                content = self.binary[:size]
            elif isinstance(uri, str) and uri.startswith(PREFIXES):
                content = memoryview(base64.b64decode(uri.split(',', 1)[1], validate=True))
            elif isinstance(uri, str) and uri and not uri.lower().startswith('data:'):
                return None
            else:
                raise ValueError('invalid or unsupported image buffer')
            if len(content) != size:
                raise ValueError('truncated embedded image buffer')
            self.blobs[i] = content
        return self.blobs[i][start:start+n]

    def inspect(self, index):
        image = obj(record(self.doc, 'images', index), 'image')
        if index in self.images:
            return self.images[index]
        if ('uri' in image) == ('bufferView' in image):
            raise ValueError('supply an image URI or bufferView exclusively')
        mime = image.get('mimeType')
        if 'mimeType' in image and mime not in MIMES:
            raise ValueError('only core PNG and JPEG images are supported')
        content = None
        if 'uri' in image:
            uri = image['uri']
            if not isinstance(uri, str) or not uri:
                raise ValueError('empty image URI')
            if uri.lower().startswith('data:'):
                header, _, encoded = uri.partition(',')
                if header not in ('data:image/png;base64', 'data:image/jpeg;base64'):
                    raise ValueError('use a base64 PNG or JPEG data URI')
                if mime and mime != header[5:-7]:
                    raise ValueError('inconsistent embedded image type')
                mime = header[5:-7]
                content = base64.b64decode(encoded, validate=True)
        else:
            if not mime:
                raise ValueError('image bufferViews require a MIME type')
            content = self.embedded_view(image['bufferView'])
        if content is not None:
            self.remaining -= len(content)
            if self.remaining < 0:
                raise ValueError('split the file to inspect at most 256 MiB of image data')
            size, source = dimensions(content, mime), 'embedded_header'
        else:
            size = self.overrides.pop(index, None)
            source = 'supplied_dimensions' if size else 'unread_external'
        entry = {'image': index, 'size_px': size, 'source': source, 'slots': [], 'transfers': []}
        self.images[index] = entry
        return entry


def binding(doc, images, spec, name):
    obj(spec, name, True)
    texture_id = spec.get('index')
    tex = obj(record(doc, 'textures', texture_id), 'texture')
    if 'sampler' in tex:
        obj(record(doc, 'samplers', tex['sampler']), 'sampler')
    image = images.inspect(tex.get('source'))
    transfer, channels = SLOTS[name]
    if name not in image['slots']:
        image['slots'].append(name)
    if transfer not in image['transfers']:
        image['transfers'].append(transfer)
    base = uint(spec.get('texCoord', 0), 'texCoord')
    result = {'slot': name, 'texture': texture_id, 'image': tex['source'], 'channels': channels,
              'transfer': transfer, 'uv': base}
    if 'extensions' in spec:
        ext = obj(spec['extensions'], 'texture extensions')
        if set(ext) != {TRANSFORM}:
            raise ValueError('only KHR_texture_transform is supported on texture info')
        tx = obj(ext[TRANSFORM], 'texture transform')
        result.update(uv=uint(tx.get('texCoord', base), 'transform texCoord'),
                      fallback_uv=base, scale=vec(tx.get('scale', [1, 1]), 2, 'UV scale', False),
                      offset=vec(tx.get('offset', [0, 0]), 2, 'UV offset', False),
                      rotation=number(tx.get('rotation', 0), 'UV radians', -math.inf, math.inf))
    if name == 'normalTexture':
        result['normal_scale'] = number(spec.get('scale', 1), 'normal scale', -math.inf, math.inf)
    if name == 'occlusionTexture':
        result['strength'] = number(spec.get('strength', 1), 'occlusion strength')
    return result


def material(doc, images, index):
    mat = obj(record(doc, 'materials', index), 'material') if index is not None else {}
    pbr = obj(mat.get('pbrMetallicRoughness', {}), 'PBR')
    alpha = mat.get('alphaMode', 'OPAQUE')
    if alpha not in ('OPAQUE', 'BLEND', 'MASK') or type(mat.get('doubleSided', False)) is not bool:
        raise ValueError('invalid alpha mode or double-sided flag')
    textures = []
    for slot in SLOTS:
        owner = pbr if slot in ('baseColorTexture', 'metallicRoughnessTexture') else mat
        if slot in owner:
            textures.append(binding(doc, images, owner[slot], slot))
    return {'material': index, 'base_rgba': vec(pbr.get('baseColorFactor', [1]*4), 4, 'base color'),
            'metallic': number(pbr.get('metallicFactor', 1), 'metallic'),
            'roughness': number(pbr.get('roughnessFactor', 1), 'roughness'),
            'emissive_rgb': vec(mat.get('emissiveFactor', [0]*3), 3, 'emissive'),
            'alpha': alpha, 'cutoff': number(mat.get('alphaCutoff', .5), 'alpha cutoff', 0, math.inf),
            'double_sided': mat.get('doubleSided', False), 'textures': textures}

def geometry(doc, prim, mat):
    attrs = obj(prim.get('attributes'), 'primitive attributes')
    position = record(doc, 'accessors', attrs.get('POSITION'))
    count = uint(position.get('count'), 'vertex count', 1)
    errors, warnings = [], []

    def check(key, kind, uv=False):
        acc = record(doc, 'accessors', attrs[key])
        comp = acc.get('componentType')
        if (uint(acc.get('count'), 'attribute count', 1) != count or acc.get('type') != kind or
                comp not in ((5121, 5123, 5126) if uv else (5126,)) or
                acc.get('normalized', False) is not (comp != 5126)):
            errors.append('invalid_' + key)

    check('POSITION', 'VEC3')
    for key, kind in [('NORMAL', 'VEC3'), ('TANGENT', 'VEC4')]:
        if key in attrs:
            check(key, kind)
    if 'NORMAL' not in attrs:
        warnings.append('flat_normals_required')
        if 'TANGENT' in attrs:
            warnings.append('provided_tangents_ignored')
    for spec in mat['textures']:
        required = {spec['uv']}
        if TRANSFORM not in doc.get('extensionsRequired', []) and 'fallback_uv' in spec:
            required.add(spec['fallback_uv'])
        for uv in sorted(required):
            key = f'TEXCOORD_{uv}'
            if key not in attrs:
                errors.append('missing_' + key)
            else:
                check(key, 'VEC2', True)
        if spec['slot'] == 'normalTexture':
            if 'TANGENT' not in attrs or 'NORMAL' not in attrs:
                warnings.append('verify_generated_tangent_basis')
            if spec['normal_scale'] == 0:
                warnings.append('normal_detail_disabled')
        if spec['slot'] == 'emissiveTexture' and not any(mat['emissive_rgb']):
            warnings.append('emissive_texture_multiplied_by_zero')
        if spec['slot'] == 'occlusionTexture' and not spec['strength']:
            warnings.append('occlusion_disabled')
        if 'scale' in spec and 0 in spec['scale']:
            warnings.append('collapsed_uv_axis')
    if mat['alpha'] == 'BLEND':
        warnings.append('review_transparency_order_and_overdraw')
    if mat['alpha'] == 'MASK' and mat['base_rgba'][3] < mat['cutoff']:
        warnings.append('alpha_factor_below_cutoff')
    if mat['alpha'] == 'OPAQUE' and mat['base_rgba'][3] < 1:
        warnings.append('alpha_ignored_in_opaque_mode')
    if mat['double_sided']:
        warnings.append('review_backfaces_and_cost')
    if mat['metallic'] == 1 and not any(s['slot'] == 'metallicRoughnessTexture' for s in mat['textures']):
        warnings.append('fully_metallic_confirm_intent')
    return sorted(set(errors)), sorted(set(warnings))


def audit(doc, binary=None, sizes=None, fmt='rgba8', mips=False, max_mib=None):
    if max_mib is not None:
        number(max_mib, 'max MiB', 0, 1e12)
    if fmt not in ('rgba8', '4x4-8', '4x4-16'):
        raise ValueError('unknown storage format')
    images = Images(doc, binary, sizes or {})
    materials, results = {}, []
    for i in range(len(table(doc, 'meshes'))):
        mesh = obj(record(doc, 'meshes', i), 'mesh')
        for j in range(len(table(mesh, 'primitives'))):
            if len(results) >= 50_000:
                raise ValueError('split exports above 50000 primitives')
            prim = obj(record(mesh, 'primitives', j), 'primitive')
            index = uint(prim['material'], 'material index') if 'material' in prim else None
            if index not in materials:
                materials[index] = material(doc, images, index)
            errors, warnings = geometry(doc, prim, materials[index])
            results.append({'mesh': i, 'primitive': j, 'material': index,
                            'errors': errors, 'review': warnings})
    if images.overrides:
        raise ValueError('provide --size only for a used, external image without a readable header')
    total, split, unknown = 0, 0, []
    for item in images.images.values():
        item['review'] = []
        if len(item['transfers']) > 1:
            item['review'].append('check_separate_color_and_data_views')
        if item['size_px'] is None:
            unknown.append(item['image'])
            item['review'].append('supply_external_dimensions_for_budget')
            item['estimated_bytes'] = None
            continue
        estimate = texture(item['size_px'], fmt, mips)['total_bytes']
        item['estimated_bytes'] = estimate
        total += estimate
        split += estimate*len(item['transfers'])
    verdict = None
    if max_mib is not None:
        if total > max_mib*1048576:
            verdict = False
        elif not unknown:
            verdict = True
    valid = not any(row['errors'] for row in results)
    passed = valid and (verdict if max_mib is not None else True)
    return {'pass': passed, 'bindings_pass': valid, 'materials': list(materials.values()),
            'primitives': results, 'images': list(images.images.values()),
            'estimate': {'format': fmt, 'full_mips': mips, 'known_image_bytes': total,
                         'known_bytes_if_separate_transfers': split,
                         'unknown_image_indices': sorted(unknown), 'max_mib': max_mib,
                         'budget_pass': verdict},
            'scope': 'Core bindings and header sizes only. Review flags are not failures. '
                     'Budget counts each used image index once. Measure actual residency separately.'}


def size_arg(text):
    if not re.fullmatch(r'(0|[1-9][0-9]{0,8})=[1-9][0-9]{0,6}x[1-9][0-9]{0,6}', text):
        raise argparse.ArgumentTypeError('use INDEX=WIDTHxHEIGHT in pixels')
    index, dimensions = text.split('=')
    return int(index), [int(k) for k in dimensions.split('x')]


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('--format', dest='fmt', choices=['rgba8', '4x4-8', '4x4-16'], default='rgba8')
    p.add_argument('--mips', action='store_true', help='Estimate the full mip chain')
    p.add_argument('--max-mib', type=float, help='Optional budget for one copy per used image index')
    p.add_argument('--size', type=size_arg, action='append', default=[], help='External INDEX=WIDTHxHEIGHT')
    a = p.parse_args()
    try:
        if len(dict(a.size)) != len(a.size):
            raise ValueError('duplicate image dimension override')
        doc, binary = parse(read_file(a.input), (TRANSFORM,))
        result = audit(doc, binary, dict(a.size), a.fmt, a.mips, a.max_mib)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, ArithmeticError, RecursionError, OSError) as exc:
        p.error(str(exc))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
