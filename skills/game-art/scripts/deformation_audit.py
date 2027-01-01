"""Check measured contact, grip, cloth and settling probes. Python 3.10+, millimeters, XYZW."""
import argparse
import json
import math
from pathlib import Path
import sys

# Small numerical guard for operations on coordinates in the documented range.
EPS = 1e-7
MAX_BYTES = 16 * 1024 * 1024


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError('duplicate field ' + repr(key))
        result[key] = value
    return result


def fields(d, expected):
    if not isinstance(d, dict) or set(d) != set(expected.split()):
        raise ValueError('expected fields ' + expected)


def number(x, label, low=0, high=1_000_000):
    if type(x) not in (int, float) or not low <= x <= high:
        raise ValueError(f'{label} must be a finite number in [{low},{high}]')
    return float(x)


def integer(x, label, low=0, high=10**9):
    if type(x) is not int or not low <= x <= high:
        raise ValueError(f'{label} must be an integer in [{low},{high}]')
    return x


def vector(x, size=3):
    if not isinstance(x, list) or len(x) != size:
        raise ValueError(f'expected a vector of length {size}')
    return tuple(number(a, 'coordinate', -1_000_000) for a in x)


def unit(x, size):
    v = vector(x, size)
    length = math.hypot(*v)
    if abs(length - 1) > 1e-4:
        raise ValueError('supply a unit normal or unit XYZW quaternion')
    return tuple(a / length for a in v)


def dot(a, b):
    return sum(x * y for x, y in zip(a, b))


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def add_scaled(p, v, k):
    return tuple(x + k * y for x, y in zip(p, v))


def cross(a, b):
    return (a[1]*b[2] - a[2]*b[1], a[2]*b[0] - a[0]*b[2], a[0]*b[1] - a[1]*b[0])


def inverse_rotate(v, q):
    # Conjugate of the support-to-world unit quaternion, vector part first.
    axis = tuple(-x for x in q[:3])
    c = cross(axis, v)
    return add_scaled(add_scaled(v, c, 2*q[3]), cross(axis, c), 2)


def clamp01(x):
    return min(1.0, max(0.0, x))


def point_segment(p, axis):
    """Distance from p to a segment from the origin to axis."""
    length2 = dot(axis, axis)
    if not length2:
        return math.hypot(*p)
    return math.hypot(*add_scaled(p, axis, -clamp01(dot(p, axis) / length2)))


def sweep(start, end, axis):
    """Minimum distance and its fraction for a linear point path and a fixed segment.

    Split at both cap/shaft transitions. On each piece the residual to the
    nearest point is affine. Minimize its squared length on that interval.
    """
    v = sub(end, start)
    length2 = dot(axis, axis)
    cuts = [0.0, 1.0]
    if length2:
        a, b = dot(start, axis) / length2, dot(v, axis) / length2
        if b:
            cuts.extend(t for t in (-a/b, (1-a)/b) if 0 < t < 1)
    cuts.sort()
    candidates = list(cuts)
    for left, right in zip(cuts, cuts[1:]):
        origin, velocity = start, v
        if length2:
            u = a + b * ((left + right) / 2)
            if u >= 1:
                origin = sub(start, axis)
            elif u > 0:
                origin = add_scaled(start, axis, -a)
                velocity = add_scaled(v, axis, -b)
        d2 = dot(velocity, velocity)
        if d2:
            candidates.append(min(right, max(left, -dot(origin, velocity)/d2)))
    return min((point_segment(add_scaled(start, v, t), axis), t) for t in candidates)


def rows(probe, width):
    previous = None
    data = probe['samples']
    if not isinstance(data, list) or not 2 <= len(data) <= 100000:
        raise ValueError('need 2 to 100000 consecutive samples per probe')
    for row in data:
        if not isinstance(row, list) or len(row) != width:
            raise ValueError(f'expected {width} sample fields including tick')
        tick = integer(row[0], 'tick')
        if previous is not None and tick != previous + 1:
            raise ValueError('ticks must be consecutive. Split releases, cuts and resets into new probes')
        previous = tick
        yield row


def contact(p):
    fields(p, 'id kind anchor_local_mm normal_local max_slide_mm max_gap_mm max_penetration_mm samples')
    anchor = vector(p['anchor_local_mm'])
    normal = unit(p['normal_local'], 3)
    limits = [number(p[name], name) for name in ('max_slide_mm', 'max_gap_mm', 'max_penetration_mm')]
    maxima = [-1.0] * 3
    ticks = [None] * 3
    first = None
    for t, marker, center, orientation in rows(p, 4):
        local = inverse_rotate(sub(vector(marker), vector(center)), unit(orientation, 4))
        displacement = sub(local, anchor)
        height = dot(displacement, normal)
        lateral = math.hypot(*add_scaled(displacement, normal, -height))
        values = [lateral, max(0.0, height), max(0.0, -height)]
        for i, value in enumerate(values):
            if value > maxima[i]:
                maxima[i], ticks[i] = value, t
            if first is None and value > limits[i] + EPS:
                first = t
    result = {'pass': first is None, 'first_failed_tick': first}
    for key, value, tick in zip(('slide', 'gap', 'penetration'), maxima, ticks):
        result['peak_' + key + '_mm'] = value
        result['peak_' + key + '_tick'] = tick
    return result


def conjugate(q):
    return (-q[0], -q[1], -q[2], q[3])


def multiply(a, b):
    # Hamilton product. Both inputs are unit rotations in XYZW order.
    va, vb = a[:3], b[:3]
    v = add_scaled(add_scaled(cross(va, vb), va, b[3]), vb, a[3])
    return (*v, a[3]*b[3] - dot(va, vb))


def grip(p):
    """Compare a hand's grip frame to its target and check geometric wrist reach."""
    fields(p, 'id kind upper_mm lower_mm grip_in_wrist_mm grip_in_wrist_xyzw '
           'max_position_mm max_angle_deg max_unreachable_mm samples')
    a = number(p['upper_mm'], 'upper_mm', 1e-5)
    b = number(p['lower_mm'], 'lower_mm', 1e-5)
    offset = vector(p['grip_in_wrist_mm'])
    local = unit(p['grip_in_wrist_xyzw'], 4)
    names = ('position_mm', 'angle_deg', 'unreachable_mm')
    limits = [number(p['max_' + k], k, 0, 180 if k == 'angle_deg' else 1e6) for k in names]
    result = {'pass': True, 'first_failed_tick': None, 'failed_by': {}}
    for t, shoulder, wrist, wrist_q, target, target_q in rows(p, 6):
        actual, desired = unit(wrist_q, 4), unit(target_q, 4)
        target = vector(target)
        # The grip offset is a rigid local transform, not a vector in world axes.
        required = multiply(desired, conjugate(local))
        goal = sub(target, inverse_rotate(offset, conjugate(required)))
        d = math.dist(vector(shoulder), goal)
        unreachable = max(0.0, abs(a - b) - d, d - a - b)
        marker = add_scaled(vector(wrist), inverse_rotate(offset, conjugate(actual)), 1)
        position = math.dist(marker, target)
        # atan2 is stable near zero. q and -q describe the same orientation.
        delta = multiply(conjugate(required), actual)
        angle = math.degrees(2 * math.atan2(math.hypot(*delta[:3]), abs(delta[3])))
        for key, value, limit in zip(names, (position, angle, unreachable), limits):
            if value > result.get('peak_' + key, -1):
                result['peak_' + key] = value
                result['peak_' + key.rsplit('_', 1)[0] + '_tick'] = t
            if value > limit + EPS:
                if result['pass']:
                    result.update({'pass': False, 'first_failed_tick': t})
                result['failed_by'].setdefault(key, t)
    return result


def capsule(p):
    fields(p, 'id kind radius_mm extra_gap_mm mode samples')
    r = number(p['radius_mm'], 'radius_mm', 1e-5)
    gap = number(p['extra_gap_mm'], 'extra_gap_mm')
    mode = p['mode']
    if mode not in ('sampled', 'linear_sweep'):
        raise ValueError('mode must be sampled or linear_sweep')
    previous = None
    first_bad = first_sweep = None
    worst, when = math.inf, None
    for t, point, begin, end in rows(p, 4):
        a = vector(begin)
        position, axis = sub(vector(point), a), sub(vector(end), a)
        d = point_segment(position, axis)
        if d < r + gap - EPS and first_bad is None:
            first_bad = t
        if previous is not None and mode == 'linear_sweep':
            prior, old_axis = previous
            if math.dist(axis, old_axis) > EPS:
                raise ValueError('linear_sweep requires a translating capsule with a constant axis vector')
            closest, fraction = sweep(prior, position, axis)
            if closest < worst:
                worst, when = closest, (t - 1) + fraction
            if closest < r + gap - EPS and first_sweep is None:
                first_sweep = [t - 1, t]
        if d < worst:
            worst, when = d, t
        previous = position, axis
    return {'pass': first_bad is None and first_sweep is None, 'mode': mode,
            'first_failed_tick': first_bad, 'first_failed_sweep_interval': first_sweep,
            'closest_at_tick': when, 'min_raw_clearance_mm': worst - r,
            'min_margin_mm': worst - r - gap}


def edge(p):
    fields(p, 'id kind rest_mm max_extension_pct max_compression_pct samples')
    rest = number(p['rest_mm'], 'rest_mm', 1e-5)
    upper = number(p['max_extension_pct'], 'max_extension_pct')
    lower = -number(p['max_compression_pct'], 'max_compression_pct', 0, 100)
    first = None
    low, high = math.inf, -math.inf
    for t, a, b in rows(p, 3):
        strain = 100 * (math.dist(vector(a), vector(b)) / rest - 1)
        if first is None and (strain < lower - EPS or strain > upper + EPS):
            first = t
        if strain > high:
            high, high_tick = strain, t
        if strain < low:
            low, low_tick = strain, t
    return {'pass': first is None, 'first_failed_tick': first,
            'min_strain_pct': low, 'min_tick': low_tick, 'max_strain_pct': high, 'max_tick': high_tick}


def settle(p):
    fields(p, 'id kind band_mm max_peak_mm deadline_ticks hold_ticks samples')
    band = number(p['band_mm'], 'band_mm')
    peak_limit = number(p['max_peak_mm'], 'max_peak_mm', band)
    deadline = integer(p['deadline_ticks'], 'deadline_ticks')
    hold = integer(p['hold_ticks'], 'hold_ticks', 1)
    peak = -1.0
    start = candidate = first = None
    for t, signed_offset in rows(p, 2):
        if start is None:
            start = candidate = t
        offset = abs(number(signed_offset, 'offset', -1_000_000))
        if offset > peak:
            peak, peak_tick = offset, t
        if offset > band + EPS:
            candidate = t + 1
        if first is None and offset > peak_limit + EPS:
            first = t
    if t - start < deadline + hold:
        raise ValueError('settling needs coverage through the deadline plus the hold duration')
    settled = candidate if t - candidate >= hold else None
    on_time = settled is not None and settled <= start + deadline
    return {'pass': first is None and on_time, 'first_peak_violation_tick': first,
            'peak_mm': peak, 'peak_tick': peak_tick, 'settled_from_tick': settled,
            'within_deadline': on_time}


CHECKS = {'contact': contact, 'grip': grip, 'capsule': capsule, 'edge': edge, 'settle': settle}


def audit(data):
    fields(data, 'tick_hz probes')
    hz = number(data['tick_hz'], 'tick_hz', 1e-3, 100000)
    probes = data['probes']
    if not isinstance(probes, list) or not 1 <= len(probes) <= 500:
        raise ValueError('supply 1 to 500 probes')
    seen, results = set(), []
    for i, probe in enumerate(probes):
        if not isinstance(probe, dict):
            raise ValueError(f'probe {i} must be an object')
        label, kind = probe.get('id'), probe.get('kind')
        if (not isinstance(label, str) or not label.strip() or len(label) > 120
                or label != label.strip() or label in seen or not label.isprintable()):
            raise ValueError('supply unique plain probe IDs')
        if not isinstance(kind, str) or kind not in CHECKS:
            raise ValueError(f'{label}: unknown kind')
        seen.add(label)
        try:
            result = CHECKS[kind](probe)
        except ValueError as exc:
            raise ValueError(f'{label}: {exc}') from exc
        results.append({'id': label, 'kind': kind, 'samples': len(probe['samples']), **result})
    return {'tick_hz': hz, 'pass': all(item['pass'] for item in results), 'probes': results}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='JSON, see templates/character-acceptance.md')
    args = parser.parse_args()
    try:
        with args.input.open('rb') as f:
            raw = f.read(MAX_BYTES + 1)
        if len(raw) > MAX_BYTES:
            raise ValueError('split inputs larger than 16 MiB')
        result = audit(json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        parser.error(str(exc))
    return 0 if result['pass'] else 1


if __name__ == '__main__':
    sys.exit(main())
