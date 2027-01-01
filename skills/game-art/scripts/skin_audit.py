"""Inspect glTF 2.0 skin influences and a project limit without importing textures or using a network."""
import argparse
import base64
from collections import Counter
import json
import math
from pathlib import Path
import re
import struct
import sys

MAX_BYTES = 256 * 1024 * 1024
MAX_WORK = 24_000_000
FORMATS = {5121: ('B', 255), 5123: ('H', 65535), 5126: ('f', 1)}
PREFIXES = ('data:application/octet-stream;base64,', 'data:application/gltf-buffer;base64,')


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate JSON field ' + repr(key))
        result[key] = value
    return result


def nonfinite(name):
    raise ValueError('nonfinite JSON number ' + name)


def uint(x, name, lo=0, hi=2**32-1):
    if type(x) is not int or not lo <= x <= hi:
        raise ValueError(f'{name} must be an integer in [{lo},{hi}]')
    return x


def table(obj, name):
    seq = obj.get(name)
    if not isinstance(seq, list) or not seq:
        raise ValueError(f'expected nonempty {name} array')
    return seq


def record(obj, name, i):
    seq = table(obj, name)
    item = seq[uint(i, name + ' index', hi=len(seq)-1)]
    if not isinstance(item, dict):
        raise ValueError(f'{name}[{i}] must be an object')
    return item


def read_file(path):
    with path.open('rb') as f:
        data = f.read(MAX_BYTES + 1)
    if len(data) > MAX_BYTES:
        raise ValueError('use a file no larger than 256 MiB')
    return data


def parse(raw, supported=()):
    """Read JSON or GLB with a JSON chunk and an optional BIN chunk."""
    binary = None
    if raw[:4] == b'glTF':
        if len(raw) < 20 or struct.unpack_from('<II', raw, 4) != (2, len(raw)):
            raise ValueError('expected a complete glTF 2 GLB')
        pos, chunks = 12, []
        while pos < len(raw):
            if pos + 8 > len(raw) or len(chunks) >= 2:
                raise ValueError('expected JSON followed by at most one BIN chunk')
            size, name = struct.unpack_from('<I4s', raw, pos)
            pos += 8
            if size % 4 or pos + size > len(raw) or name != (b'JSON', b'BIN\0')[len(chunks)]:
                raise ValueError('unsupported GLB chunk layout or length')
            chunks.append(memoryview(raw)[pos:pos+size])
            pos += size
        raw = bytes(chunks[0])
        if len(chunks) == 2:
            binary = chunks[1]
    doc = json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique, parse_constant=nonfinite)
    if (not isinstance(doc, dict) or not isinstance(doc.get('asset'), dict)
            or doc['asset'].get('version') != '2.0'):
        raise ValueError('expected glTF asset.version 2.0')
    required = doc.get('extensionsRequired', [])
    if not isinstance(required, list) or any(ext not in supported for ext in required):
        raise ValueError('export uncompressed core data without required extensions for this check')
    return doc, binary


def buffers(doc, binary=None, supplied=None):
    """Only read embedded bytes or the one external file explicitly supplied by the caller."""
    result = []
    remaining = MAX_BYTES
    used = False
    for i in range(len(table(doc, 'buffers'))):
        item = record(doc, 'buffers', i)
        size = uint(item.get('byteLength'), 'buffer length', 1, remaining)
        remaining -= size
        uri = item.get('uri')
        if i == 0 and binary is not None:
            if 'uri' in item or not size <= len(binary) <= size+3 or any(binary[size:]):
                raise ValueError('unexpected GLB buffer length, URI or padding')
            data = binary[:size]
        elif isinstance(uri, str) and uri.startswith(PREFIXES):
            data = base64.b64decode(uri.split(',', 1)[1], validate=True)
        elif (supplied is not None and not used and isinstance(uri, str) and uri
              and not uri.lower().startswith('data:')):
            data = supplied
            used = True
        else:
            raise ValueError('use embedded buffers, GLB or explicitly supply one external --buffer')
        if len(data) != size:
            raise ValueError(f'buffer {i} differs from its declared length')
        result.append(memoryview(data))
    if supplied is not None and not used:
        raise ValueError('unused external buffer')
    return result


def view(doc, data, index, role, count):
    src = record(doc, 'accessors', index)
    if 'sparse' in src or 'extensions' in src:
        raise ValueError('export dense, uncompressed skin accessors')
    comp = uint(src.get('componentType'), role + ' component type')
    norm = src.get('normalized', False)
    if comp not in FORMATS or (role == 'joint' and comp == 5126):
        raise ValueError(f'unsupported {role} component type')
    if norm is not (role == 'weight' and comp != 5126):
        raise ValueError(f'wrong normalization for {role} data')
    if src.get('type') != 'VEC4' or uint(src.get('count'), role + ' count', 1) != count:
        raise ValueError(f'{role} accessor must be VEC4 with the POSITION count')
    fmt, scale = FORMATS[comp]
    read = struct.Struct('<4' + fmt)
    info = record(doc, 'bufferViews', src.get('bufferView'))
    if 'extensions' in info:
        raise ValueError('export an uncompressed skin buffer view')
    blob = data[uint(info.get('buffer'), 'buffer index', hi=len(data)-1)]
    offset = uint(info.get('byteOffset', 0), 'view offset')
    size = uint(info.get('byteLength'), 'view size', 1)
    inner = uint(src.get('byteOffset', 0), 'accessor offset')
    stride = uint(info.get('byteStride', read.size), 'byte stride', read.size, 252)
    if stride % 4 or inner % 4 or (offset + inner) % (read.size // 4):
        raise ValueError(f'misaligned {role} data')
    if offset + size > len(blob) or inner + (count-1) * stride + read.size > size:
        raise ValueError(f'{role} accessor extends beyond its view or buffer')
    return read, blob, offset + inner, stride, scale


def values(spec, i):
    read, blob, start, stride, _ = spec
    return read.unpack_from(blob, start + i * stride)


def channels(attrs, role):
    sets = {}
    for key, index in attrs.items():
        if key.startswith(role):
            m = re.fullmatch(role + r'_(0|[1-9][0-9]?)', key)
            if not m:
                raise ValueError('unexpected influence attribute ' + key)
            sets[int(m[1])] = index
    if not sets or set(sets) != set(range(len(sets))):
        raise ValueError(f'{role} sets must start at 0 and be consecutive')
    return [sets[n] for n in range(len(sets))]


def inspect_primitive(doc, data, prim, joint_count, limit, budget):
    if not isinstance(prim, dict) or not isinstance(prim.get('attributes'), dict):
        raise ValueError('expected a primitive with attributes')
    if 'extensions' in prim:
        raise ValueError('export a core primitive without compression or extensions')
    attrs = prim['attributes']
    positions = record(doc, 'accessors', attrs.get('POSITION'))
    if positions.get('type') != 'VEC3':
        raise ValueError('expected POSITION VEC3')
    count = uint(positions.get('count'), 'vertex count', 1)
    ji, wi = channels(attrs, 'JOINTS'), channels(attrs, 'WEIGHTS')
    if len(ji) != len(wi):
        raise ValueError('unequal JOINTS and WEIGHTS sets')
    work = count * 4 * len(ji)
    if work > budget:
        raise ValueError('split the asset to inspect at most 24 million influence slots per run')
    joints = [view(doc, data, slot, 'joint', count) for slot in ji]
    weights = [view(doc, data, slot, 'weight', count) for slot in wi]
    scales = {v[-1] for v in weights}
    if len(scales) != 1:
        raise ValueError('use a single weight format across all sets of the same primitive')
    scale = scales.pop()
    counts = Counter()
    witnesses = {}
    histogram = Counter()
    largest_discard = 0.0
    worst_discard = None
    for i in range(count):
        ids, active = set(), []
        issues = set()
        for j, w in zip(joints, weights):
            for idx, value in zip(values(j, i), values(w, i)):
                if idx >= joint_count:
                    issues.add('joint_out_of_range')
                if not math.isfinite(value) or value < 0:
                    issues.add('invalid_weight')
                elif value > 0:
                    if idx in ids:
                        issues.add('repeated_active_joint')
                    ids.add(idx)
                    active.append(value)
        n = len(active)
        histogram[n] += 1
        if not n:
            issues.add('unweighted')
        if scale == 1:
            if abs(math.fsum(active) - 1.0) > 2e-7 * n:
                issues.add('weight_sum')
        elif sum(active) != scale:
            issues.add('weight_sum')
        if limit is not None and n > limit:
            issues.add('over_budget')
            if len(issues) == 1:
                discard = math.fsum(sorted(active, reverse=True)[limit:]) / scale
                if discard > largest_discard:
                    largest_discard, worst_discard = discard, i
        for key in sorted(issues):
            counts[key] += 1
            witnesses.setdefault(key, i)
    return {'vertices': count, 'sets': len(ji), 'max_active': max(histogram),
            'active_histogram': dict(sorted(histogram.items())),
            'affected_vertices': dict(counts), 'first_vertex': witnesses,
            'max_discarded_weight_on_valid_rows': largest_discard if limit is not None else None,
            'worst_discard_vertex': worst_discard}, work


def audit(doc, data, limit=None):
    if limit is not None:
        uint(limit, 'max influences', 1, 400)
    results = []
    budget = MAX_WORK
    cache = {}
    skins = {}
    for i, node in enumerate(table(doc, 'nodes')):
        if not isinstance(node, dict):
            raise ValueError('expected a node object')
        if 'skin' not in node:
            continue
        skin = record(doc, 'skins', node['skin'])
        sid = node['skin']
        if sid not in skins:
            indices = table(skin, 'joints')
            for joint in indices:
                record(doc, 'nodes', joint)
            if len(set(indices)) != len(indices):
                raise ValueError('duplicate entry in skin joint list')
            if 'inverseBindMatrices' in skin:
                ibm = record(doc, 'accessors', skin['inverseBindMatrices'])
                if (ibm.get('type') != 'MAT4' or ibm.get('componentType') != 5126
                        or uint(ibm.get('count'), 'bind count', 1) < len(indices)):
                    raise ValueError('inverse bind metadata must cover every joint with float MAT4')
            skins[sid] = len(indices)
        mesh = record(doc, 'meshes', node.get('mesh'))
        key = node['mesh'], sid
        if key in cache:
            for result in cache[key]:
                result['instances'] += 1
            continue
        group = []
        for j, prim in enumerate(table(mesh, 'primitives')):
            try:
                summary, work = inspect_primitive(doc, data, prim, skins[sid], limit, budget)
            except ValueError as exc:
                raise ValueError(f'node {i}, primitive {j}: {exc}') from exc
            budget -= work
            group.append({'first_node': i, 'instances': 1, 'mesh': node['mesh'], 'skin': sid,
                          'primitive': j, 'joint_count': skins[sid], **summary})
        cache[key] = group
        results.extend(group)
    if not results:
        raise ValueError('no skinned mesh instances to inspect')
    return {'pass': not any(r['affected_vertices'] for r in results),
            'max_influences': limit, 'primitives': results}


def inspect_file(path, limit=None, external=None):
    doc, binary = parse(read_file(path))
    supplied = read_file(external) if external is not None else None
    return audit(doc, buffers(doc, binary, supplied), limit)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='Embedded .gltf or .glb with uncompressed dense skin data')
    parser.add_argument('--max-influences', type=int, help='Project limit, optional')
    parser.add_argument('--buffer', type=Path, help='Explicit file supplying one external geometry buffer')
    args = parser.parse_args()
    try:
        result = inspect_file(args.input, args.max_influences, args.buffer)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, ArithmeticError, RecursionError, OSError) as exc:
        parser.error(str(exc))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
