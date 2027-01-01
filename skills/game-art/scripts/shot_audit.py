"""Inspect exported frame intervals, eye aim, closure markers and event times. Python 3.10+."""
import argparse
import json
import math
from pathlib import Path
import sys

MAX_BYTES = 16 * 1024 * 1024
EPS = 1e-8


def unique(pairs):
    row = {}
    for key, value in pairs:
        if key in row:
            raise ValueError(f'duplicate key {key!r}')
        row[key] = value
    return row


def fields(obj, required, optional=''):
    required, optional = set(required.split()), set(optional.split())
    if not isinstance(obj, dict) or not required <= set(obj) <= required | optional:
        raise ValueError(f'expected {sorted(required)}, optional {sorted(optional)}')


def number(value, low=0, high=1e9):
    if type(value) not in (float, int) or not low <= value <= high:
        raise ValueError(f'expected finite number in [{low}, {high}]')
    return float(value)


def integer(value, high=10**12):
    if type(value) is not int or not 0 <= value <= high:
        raise ValueError(f'expected integer in [0, {high}]')
    return value


def label(value):
    if not isinstance(value, str) or not value or value != value.strip() or len(value) > 160:
        raise ValueError('supply a nonempty trimmed label up to 160 characters')
    return value


def rows(array, empty=False):
    if not isinstance(array, list) or (not empty and not array):
        raise ValueError('expected an array of samples, nonempty except for observed_ms')
    return array


def named(array):
    seen = set()
    for row in rows(array):
        if not isinstance(row, dict):
            raise ValueError('expected a named object')
        name = label(row.get('name'))
        if name in seen:
            raise ValueError(f'duplicate name {name!r} within a section')
        seen.add(name)
        yield name, row


def xyz(v):
    if len(rows(v)) != 3:
        raise ValueError('supply xyz triples')
    return tuple(number(c, -1e7, 1e7) for c in v)


def angle(sample):
    start, target, axis = (xyz(sample[k]) for k in ('origin_mm', 'target_mm', 'axis'))
    ray = tuple(t - s for t, s in zip(target, start))
    if min(math.hypot(*ray), math.hypot(*axis)) < EPS:
        raise ValueError('zero aim axis or target at eye origin')
    cross = [axis[i-1] * ray[i] - axis[i] * ray[i-1] for i in range(3)]
    dot = sum(a*b for a, b in zip(axis, ray))
    return math.degrees(math.atan2(math.hypot(*cross), dot))


def first_failure(samples, limit):
    return next((item for item in samples if item[1] > limit + EPS), None)


def distribution(values):
    ordered = sorted(values)
    n = len(values)
    return {f'p{q}_ms': ordered[(q*n+99)//100-1] for q in (50, 95, 99)}


def profile(run):
    fields(run, 'name target_fps allowed_over max_interval_ms frames')
    budget = 1000 / number(run['target_fps'], .1, 10000)
    cap = number(run['max_interval_ms'], 0, 1e6)
    frames = rows(run['frames'])
    allowed = integer(run['allowed_over'], len(frames))
    if cap + EPS < budget:
        raise ValueError('max_interval_ms must cover the nominal budget')
    samples, indexed = [], {}
    costs = {'cpu_ms': [], 'gpu_ms': []}
    streak = longest = 0
    for frame in frames:
        fields(frame, 'id interval_ms event', 'cpu_ms gpu_ms')
        index = integer(frame['id'])
        if samples and index != samples[-1][0]+1:
            raise ValueError('supply consecutive frame IDs in each run')
        elapsed = number(frame['interval_ms'], 1e-6, 1e6)
        indexed[index] = label(frame['event'])
        samples.append((index, elapsed))
        for key, values in costs.items():
            if key in frame:
                values.append(number(frame[key], 0, 1e6))
        streak = streak+1 if elapsed > budget + EPS else 0
        longest = max(longest, streak)
    n = len(samples)
    for key, values in costs.items():
        if values and len(values) != n:
            raise ValueError(f'supply {key} for every frame of this run or omit it')
    elapsed = [t for _, t in samples]
    total = math.fsum(elapsed)
    excess = [t-budget for t in elapsed if t > budget + EPS]

    def locate(item):
        if item is None:
            return None
        index, duration = item
        return {'id': index, 'event': indexed[index], 'interval_ms': duration}

    worst = max(samples, key=lambda item: item[1])
    failures = []
    if len(excess) > allowed:
        failures.append('over_count')
    if worst[1] > cap + EPS:
        failures.append('peak')
    return {
        'n': n, 'budget_ms': budget, 'total_ms': total, 'mean_ms': total/n,
        'fps_over_intervals': 1000*n/total, **distribution(elapsed),
        'over_count': len(excess), 'allowed_over': allowed, 'max_interval_ms': cap,
        'longest_over': longest, 'excess_ms': math.fsum(excess),
        'first_over': locate(first_failure(samples, budget)), 'worst': locate(worst),
        'separate_timings': {k: distribution(v) for k, v in costs.items() if v},
        'failed': failures,
    }


def probe(track, gaze):
    unit = 'deg' if gaze else 'mm'
    key = 'limit_'+unit
    fields(track, 'name start_ms end_ms max_step_ms samples '+key)
    start = number(track['start_ms'])
    end = number(track['end_ms'], start)
    step = number(track['max_step_ms'], 1e-6)
    limit = number(track[key], 0, 180 if gaze else 1e6)
    points = []
    for point in rows(track['samples']):
        fields(point, 't_ms origin_mm target_mm axis' if gaze else 't_ms upper_mm lower_mm')
        t = number(point['t_ms'], start, end)
        if points and t <= points[-1][0]:
            raise ValueError('probe times must increase strictly')
        error = angle(point) if gaze else math.dist(xyz(point['upper_mm']), xyz(point['lower_mm']))
        points.append((t, error))
    worst = max(points, key=lambda pair: pair[1])
    gaps = [b[0]-a[0] for a, b in zip(points, points[1:])]
    incomplete = (points[0][0] != start or points[-1][0] != end or max(gaps, default=0) > step+EPS)
    first = first_failure(points, limit)
    failures = ['coverage'] if incomplete else []
    if first:
        failures.append('error')
    return {'n': len(points), key: limit, 'peak_'+unit: worst[1], 'peak_at_ms': worst[0],
            'first_over_ms': first[0] if first else None, 'largest_step_ms': max(gaps, default=0),
            'failed': failures}


def event(item):
    fields(item, 'name target_ms tolerance_ms observed_ms')
    target = number(item['target_ms'])
    limit = number(item['tolerance_ms'])
    times = [number(t) for t in rows(item['observed_ms'], empty=True)]
    delta = times[0]-target if len(times) == 1 else None
    if not times:
        result = ['missing']
    elif len(times) != 1:
        result = ['duplicate']
    else:
        result = ['timing'] if abs(delta) > limit+EPS else []
    return {'n': len(times), 'target_ms': target, 'tolerance_ms': limit,
            'signed_error_ms': delta, 'offsets_ms': [t-target for t in times], 'failed': result}


def audit(data):
    fields(data, 'shot', 'runs gaze closure events')
    if len(data) == 1:
        raise ValueError('supply at least one measurement section')
    report = {'shot': label(data['shot']), 'failed_checks': 0}
    for group, check in [('runs', profile), ('gaze', lambda row: probe(row, True)),
                         ('closure', lambda row: probe(row, False)), ('events', event)]:
        if group not in data:
            continue
        report[group] = {}
        for name, item in named(data[group]):
            try:
                result = check(item)
            except ValueError as exc:
                raise ValueError(f'{group}/{name}: {exc}') from exc
            report[group][name] = result
            report['failed_checks'] += bool(result['failed'])
    return report


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('input', type=Path)
    args = cli.parse_args()
    try:
        with args.input.open('rb') as stream:
            raw = stream.read(MAX_BYTES+1)
        if len(raw) > MAX_BYTES:
            raise ValueError('input above 16 MiB')
        report = audit(json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique))
        print(json.dumps(report, indent=2, allow_nan=False))
        return int(report['failed_checks'] > 0)
    except (OSError, ValueError, RecursionError, OverflowError) as exc:
        print('invalid input:', exc, file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
