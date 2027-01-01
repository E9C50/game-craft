"""Compare full and pruned linear blend skinning on one core glTF mesh primitive."""
import argparse
from bisect import bisect_right
import json
import math
from pathlib import Path
import struct
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from skin_audit import (MAX_WORK, buffers, channels, inspect_primitive, parse,
                        read_file, record, table, uint, values, view)

# Internal matrices are row-major, affine, with column vectors. Distances are meters.
IDENTITY = (1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0)
DEFAULTS = {'translation': (0, 0, 0), 'rotation': (0, 0, 0, 1), 'scale': (1, 1, 1)}
WIDTH = {'SCALAR': 1, 'VEC3': 3, 'VEC4': 4, 'MAT4': 16}
MAX_SAMPLES = 20_000
MAX_KEYS = 500_000


def vector(seq, n, label):
    if (not isinstance(seq, (list, tuple)) or len(seq) != n
            or not all(type(x) in (float, int) and math.isfinite(x) for x in seq)):
        raise ValueError(f'{label} must contain {n} finite numbers')
    return tuple(map(float, seq))


def floats(doc, data, index, kind, label, cap, vertex=False):
    a = record(doc, 'accessors', index)
    count = uint(a.get('count'), label + ' count', 1, cap)
    if (a.get('type') != kind or a.get('componentType') != 5126
            or a.get('normalized', False) is not False or 'sparse' in a or 'extensions' in a):
        raise ValueError(f'{label} requires dense uncompressed float {kind}')
    info = record(doc, 'bufferViews', a.get('bufferView'))
    if 'extensions' in info or ('byteStride' in info and not vertex):
        raise ValueError(f'unsupported {label} buffer layout')
    src = data[uint(info.get('buffer'), label + ' buffer index', hi=len(data)-1)]
    start = uint(info.get('byteOffset', 0), label + ' view offset')
    size = uint(info.get('byteLength'), label + ' view length', 1)
    offset = uint(a.get('byteOffset', 0), label + ' byte offset')
    width = WIDTH[kind]
    unpack = struct.Struct('<' + str(width) + 'f')
    stride = uint(info.get('byteStride', unpack.size), label + ' stride', unpack.size, 252)
    if (start % 4 or offset % 4 or stride % 4 or start + size > len(src)
            or offset + (count-1)*stride + unpack.size > size):
        raise ValueError(f'misaligned or truncated {label} data')
    return [vector(unpack.unpack_from(src, start+offset+i*stride), width, label)
            for i in range(count)]


def affine(raw):
    m = vector(raw, 16, 'matrix')
    if m[3::4] != (0, 0, 0, 1):
        raise ValueError('expected an affine matrix in glTF column-major order')
    return tuple(m[c*4+r] for r in range(3) for c in range(4))


def mul(a, b):
    out = tuple(a[r]*b[c] + a[r+1]*b[c+4] + a[r+2]*b[c+8]
                + (a[r+3] if c == 3 else 0) for r in (0, 4, 8) for c in range(4))
    if not all(map(math.isfinite, out)):
        raise ValueError('nonfinite transform in hierarchy')
    return out


def transform(m, v):
    x, y, z = v
    return tuple(x*m[i] + y*m[i+1] + z*m[i+2] + m[i+3] for i in (0, 4, 8))


def unit(q):
    norm = math.hypot(*q)
    if abs(norm - 1) > 1e-4:
        raise ValueError('expected a unit rotation quaternion')
    return tuple(v/norm for v in q)


def trs(translation, rotation, scale):
    x, y, z, w = rotation
    a, b, c = scale
    return ((1-2*(y*y+z*z))*a, 2*(x*y-z*w)*b, 2*(x*z+y*w)*c, translation[0],
            2*(x*y+z*w)*a, (1-2*(x*x+z*z))*b, 2*(y*z-x*w)*c, translation[1],
            2*(x*z-y*w)*a, 2*(y*z+x*w)*b, (1-2*(x*x+y*y))*c, translation[2])


def slerp(a, b, t):
    dot = sum(x*y for x, y in zip(a, b))
    if dot < 0:
        b = tuple(-y for y in b)
        dot = -dot
    if dot >= 1 - 1e-10:
        return unit(tuple((1-t)*x + t*y for x, y in zip(a, b)))
    angle = math.acos(dot)
    left, right = math.sin((1-t)*angle), math.sin(t*angle)
    return unit(tuple((left*x + right*y) / math.sin(angle) for x, y in zip(a, b)))


def hierarchy(doc, skin):
    nodes = table(doc, 'nodes')
    if len(nodes) > 50_000:
        raise ValueError('split hierarchies with more than 50000 nodes')
    parent, poses = {}, {}
    for i in range(len(nodes)):
        node = record(doc, 'nodes', i)
        for child in table(node, 'children') if 'children' in node else []:
            record(doc, 'nodes', child)
            if child in parent:
                raise ValueError('a node has multiple parents or duplicate edges')
            parent[child] = i
        if 'matrix' in node:
            if DEFAULTS.keys() & node.keys():
                raise ValueError('matrix and TRS cannot coexist')
            poses[i] = affine(node['matrix'])
        else:
            pose = {k: vector(node.get(k, v), len(v), k) for k, v in DEFAULTS.items()}
            pose['rotation'] = unit(pose['rotation'])
            poses[i] = pose
    roots = [i for i in poses if i not in parent]
    order, root = list(roots), {i: i for i in roots}
    for i in order:
        for child in nodes[i].get('children', []):
            root[child] = root[i]
            order.append(child)
    if len(order) != len(nodes):
        raise ValueError('cycle in node hierarchy')
    joints = table(skin, 'joints')
    for j in joints:
        record(doc, 'nodes', j)
    if (len(joints) > 65536 or len(set(joints)) != len(joints)
            or len({root[j] for j in joints}) != 1):
        raise ValueError('use up to 65536 distinct joints sharing a root')
    if 'skeleton' in skin:
        record(doc, 'nodes', skin['skeleton'])
        descendants = {skin['skeleton']}
        for i in order:
            if parent.get(i) in descendants:
                descendants.add(i)
        if not descendants.issuperset(joints):
            raise ValueError('skin skeleton must be an ancestor of every joint')
    return order, parent, poses


def animation(doc, data, poses, clip, hz):
    if clip is None:
        return {}, [0.0]
    anim = record(doc, 'animations', clip)
    tracks, keys, remaining = {}, {0.0}, MAX_KEYS
    if 'extensions' in anim:
        raise ValueError('export a core TRS animation')
    for i in range(len(table(anim, 'channels'))):
        ch = record(anim, 'channels', i)
        sampler = record(anim, 'samplers', ch.get('sampler'))
        dest = ch.get('target')
        if not isinstance(dest, dict) or any('extensions' in x for x in (dest, ch, sampler)):
            raise ValueError('use core animation targets')
        j = uint(dest.get('node'), 'target node', hi=len(poses)-1)
        path = dest.get('path')
        mode = sampler.get('interpolation', 'LINEAR')
        if path not in tuple(DEFAULTS) or mode not in ('LINEAR', 'STEP'):
            raise ValueError('only STEP or LINEAR translations, rotations and scales are supported')
        if not isinstance(poses[j], dict) or (j, path) in tracks:
            raise ValueError('animation targets a matrix node or repeats a track')
        times = [t[0] for t in floats(doc, data, sampler.get('input'), 'SCALAR', 'key time', remaining)]
        if times[0] < 0 or any(b <= a for a, b in zip(times, times[1:])):
            raise ValueError('key times must be nonnegative and strictly increasing')
        output = floats(doc, data, sampler.get('output'), 'VEC4' if path == 'rotation' else 'VEC3',
                        path, len(times))
        if len(output) != len(times):
            raise ValueError('key counts differ')
        if path == 'rotation':
            output = [unit(q) for q in output]
        remaining -= len(times)
        tracks[j, path] = (times, output, mode)
        keys.update(times)
        if len(keys) > MAX_SAMPLES:
            raise ValueError('too many distinct key times')
    end = max(keys)
    if end*hz > MAX_SAMPLES:
        raise ValueError('reduce --hz or split the clip')
    keys.update(i/hz for i in range(math.floor(end*hz)+1))
    if len(keys) > MAX_SAMPLES:
        raise ValueError('limit combined key and regular samples to 20000')
    return tracks, sorted(keys)


def sample(track, path, t):
    times, output, mode = track
    k = bisect_right(times, t) - 1
    if k < 0:
        return output[0]
    if k+1 == len(times) or mode == 'STEP' or times[k] == t:
        return output[k]
    f = (t-times[k]) / (times[k+1]-times[k])
    a, b = output[k:k+2]
    if path == 'rotation':
        return slerp(a, b, f)
    return tuple((1-f)*x+f*y for x, y in zip(a, b))


def palette(tree, joints, bind, tracks, t):
    order, parent, poses = tree
    world = {}
    for j in order:
        v = poses[j]
        if isinstance(v, dict):
            v = trs(**{k: sample(tracks[j, k], k, t) if (j, k) in tracks else value
                       for k, value in v.items()})
        world[j] = mul(world[parent[j]], v) if j in parent else v
    return [mul(world[j], inv) for j, inv in zip(joints, bind)]

def select(obj, name, requested, choices):
    if requested is None:
        if len(choices) != 1:
            raise ValueError(f'select one {name} explicitly from {len(choices)} candidates')
        requested = choices[0]
    record(obj, name, requested)
    if requested not in choices:
        raise ValueError(f'{name}[{requested}] is not a suitable selection')
    return requested


def prepare_vertices(doc, data, prim, n_joints, keep, n_samples):
    info, _ = inspect_primitive(doc, data, prim, n_joints, keep, MAX_WORK)
    issues = set(info['affected_vertices']) - {'over_budget'}
    if issues:
        raise ValueError('repair weights before motion analysis: ' + ', '.join(sorted(issues)))
    attrs = prim['attributes']
    count = info['vertices']
    positions = floats(doc, data, attrs['POSITION'], 'VEC3', 'POSITION', 500_000, vertex=True)
    js = [view(doc, data, k, 'joint', count) for k in channels(attrs, 'JOINTS')]
    ws = [view(doc, data, k, 'weight', count) for k in channels(attrs, 'WEIGHTS')]
    affected = []
    visits = 0
    for i, pos in enumerate(positions):
        pairs = [(j, w) for a, b in zip(js, ws)
                 for j, w in zip(values(a, i), values(b, i)) if w > 0]
        if len(pairs) <= keep:
            continue
        visits += n_samples * len(pairs)
        if visits > MAX_WORK or len(affected) >= 250_000:
            raise ValueError('split the primitive or reduce sampling density for this influence budget')
        # Stable order resolves equal weights by their original set, then slot.
        pairs.sort(key=lambda pair: -pair[1])
        affected.append((i, pos, pairs))
    return count, affected


def displacement(palette, pos, pairs, keep):
    total = retained = 0.0
    full, slim = [0.0]*3, [0.0]*3
    for index, (j, w) in enumerate(pairs):
        q = transform(palette[j], pos)
        total += w
        for d in range(3):
            full[d] += q[d] * w
        if index < keep:
            retained += w
            for d in range(3):
                slim[d] += q[d] * w
    full = [1000*(a/total) for a in full]
    slim = [1000*(b/retained) for b in slim]
    error = math.dist(full, slim)
    if not math.isfinite(error):
        raise ValueError('nonfinite skinning result')
    return error, full, slim


def audit(doc, data, keep, max_mm=None, hz=30, node=None, primitive=None, clip=None, rest=False):
    uint(keep, 'keep', 1, 400)
    uint(hz, 'sample rate', 1, 1000)
    if max_mm is not None and (type(max_mm) not in (int, float)
                               or not math.isfinite(max_mm) or max_mm < 0):
        raise ValueError('use a finite nonnegative displacement limit in millimeters')
    if rest and clip is not None:
        raise ValueError('choose the default pose or an animation')
    candidates = [i for i, item in enumerate(table(doc, 'nodes')) if isinstance(item, dict)
                  and 'skin' in item and 'mesh' in item]
    node = select(doc, 'nodes', node, candidates)
    owner = record(doc, 'nodes', node)
    mesh = record(doc, 'meshes', owner['mesh'])
    primitive = select(mesh, 'primitives', primitive, range(len(table(mesh, 'primitives'))))
    prim = record(mesh, 'primitives', primitive)
    skin = record(doc, 'skins', owner['skin'])
    if ('targets' in prim or 'weights' in owner or 'weights' in mesh
            or any('extensions' in obj for obj in (mesh, skin, owner))):
        raise ValueError('export a core skin without morph targets, compression or extensions')
    tree = hierarchy(doc, skin)
    joints = skin['joints']
    bind = [IDENTITY]*len(joints)
    if 'inverseBindMatrices' in skin:
        mats = floats(doc, data, skin['inverseBindMatrices'], 'MAT4', 'inverse bind', 65536)
        if len(mats) < len(joints):
            raise ValueError('inverse binds must cover all joints')
        bind = [affine(m) for m in mats[:len(joints)]]
    if not rest:
        clip = select(doc, 'animations', clip, range(len(table(doc, 'animations'))))
    tracks, times = animation(doc, data, tree[2], clip, hz)
    if len(times)*len(tree[0]) > 2_000_000:
        raise ValueError('reduce the hierarchy or sample rate to at most two million node samples')
    count, affected = prepare_vertices(doc, data, prim, len(joints), keep, len(times))
    peak, first, frames = None, None, []
    over = set()
    for t in times:
        matrices = palette(tree, joints, bind, tracks, t)
        frame_max, frame_vertex, failures = 0.0, None, 0
        for i, pos, pairs in affected:
            error, full, slim = displacement(matrices, pos, pairs, keep)
            failed = max_mm is not None and error > max_mm + 1e-7
            if failed:
                over.add(i)
                failures += 1
            if frame_vertex is None or error > frame_max:
                frame_max, frame_vertex = error, i
            highest = peak is None or error > peak['error_mm']
            if highest or (failed and first is None):
                witness = {'seconds': t, 'vertex': i, 'error_mm': error,
                           'full_mm': full, 'pruned_mm': slim,
                           'kept_joint_indices': [j for j, _ in pairs[:keep]]}
                if highest:
                    peak = witness
                if failed and first is None:
                    first = witness
        frames.append({'seconds': t, 'peak_mm': frame_max, 'peak_vertex': frame_vertex,
                       'over_limit': failures if max_mm is not None else None})
    return {'pass': not over if max_mm is not None else None, 'node': node,
            'mesh': owner['mesh'], 'skin': owner['skin'], 'primitive': primitive,
            'animation': clip, 'default_pose_only': rest, 'hz': None if rest else hz,
            'keep': keep, 'max_mm': max_mm, 'vertices': count, 'pruned_vertices': len(affected),
            'samples': len(times), 'over_limit_vertices': len(over) if max_mm is not None else None,
            'peak_mm': peak['error_mm'] if peak else 0.0, 'peak': peak, 'first_over_limit': first,
            'frames': frames, 'scope': 'Sampled world-space LBS positions only. Equal weights use source order.'}


def inspect_file(path, external=None, **options):
    doc, binary = parse(read_file(path))
    supplied = read_file(external) if external is not None else None
    return audit(doc, buffers(doc, binary, supplied), **options)


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('--buffer', type=Path, help='Explicit single external geometry buffer')
    p.add_argument('--node', type=int, help='Skinned node index')
    p.add_argument('--primitive', type=int, help='Local primitive index')
    which = p.add_mutually_exclusive_group()
    which.add_argument('--animation', type=int, dest='clip', help='Animation index')
    which.add_argument('--rest', action='store_true', help='Check only the exported default pose')
    p.add_argument('--keep', type=int, required=True, help='Maximum influences after pruning')
    p.add_argument('--hz', type=int, default=30, help='Regular grid in addition to all keys')
    p.add_argument('--max-mm', type=float, help='Optional displacement limit')
    opts = vars(p.parse_args())
    try:
        result = inspect_file(opts.pop('input'), opts.pop('buffer'), **opts)
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, ArithmeticError, RecursionError, OSError) as exc:
        p.error(str(exc))
    return 1 if result['pass'] is False else 0


if __name__ == '__main__':
    sys.exit(main())
