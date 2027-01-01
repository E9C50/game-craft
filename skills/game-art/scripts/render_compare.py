"""Compare matched rendering variants on supplied frame traces and explicit visual reviews."""
import argparse
import json
import math
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from shot_audit import EPS, MAX_BYTES, fields, integer, label, named, number, profile, rows, unique


def labels(array, empty=False):
    values = [label(x) for x in rows(array, empty)]
    if len(set(values)) != len(values):
        raise ValueError('duplicate entry in the list of features or cues')
    return values


def inspect_run(item, window, specs):
    fields(item, 'name context peak_mib cues frames')
    if item['context'] != window['context']:
        raise ValueError('context changed within a comparison window')
    fields(window, 'name context events')
    if not isinstance(item['cues'], dict) or set(item['cues']) != set(specs['cues']):
        raise ValueError('review each required cue, using null for missing evidence')
    missed, unseen = [], []
    for cue, verdict in item['cues'].items():
        if verdict is None:
            unseen.append(cue)
        elif type(verdict) is not bool:
            raise ValueError('use true, false or null for a visual review')
        elif not verdict:
            missed.append(cue)
    memory = number(item['peak_mib'])
    frames = rows(item['frames'])
    report = profile({'name': item['name'], 'frames': frames, **specs['display']})
    if [f['event'] for f in frames] != window['events']:
        raise ValueError('frame events or counts differ from the matched route')
    if 'gpu_ms' not in report['separate_timings']:
        raise ValueError('supply per-frame GPU measurements for this comparison')
    failures = report['failed'][:]
    if missed:
        failures.append('required_visual_cue')
    if memory > specs['max_mib'] + EPS:
        failures.append('memory')
    p95 = report['separate_timings']['gpu_ms']['p95_ms']
    if p95 > specs['gpu_p95_limit_ms'] + EPS:
        failures.append('gpu_headroom')
    return {'failed': failures, 'missed_cues': missed, 'unreviewed_cues': unseen,
            'peak_mib': memory, 'gpu_p95_ms': p95, 'n': len(frames),
            'mean_gpu_ms': math.fsum(x['gpu_ms'] for x in frames)/len(frames),
            'mean_display_ms': report['mean_ms'], 'over_count': report['over_count'],
            'longest_over': report['longest_over'], 'worst_display': report['worst'],
            'separate_timings': report['separate_timings']}


def dominates(a, b):
    return (all(a[k] <= b[k] + EPS for k in a)
            and any(a[k] + EPS < b[k] for k in a))


def compare(doc):
    fields(doc, 'decision target_fps allowed_over max_interval_ms gpu_reserve_ms max_mib cues windows variants')
    display = {k: doc[k] for k in ('target_fps', 'allowed_over', 'max_interval_ms')}
    budget = 1000/number(display['target_fps'], .1, 10000)
    reserve = number(doc['gpu_reserve_ms'], 0, budget)
    if reserve >= budget or number(display['max_interval_ms'], 0, 1e6) + EPS < budget:
        raise ValueError('invalid GPU reserve or display peak limit')
    specs = {'display': display, 'max_mib': number(doc['max_mib']),
             'gpu_p95_limit_ms': budget-reserve, 'cues': labels(doc['cues'])}
    windows = dict(named(doc['windows']))
    for w in windows.values():
        fields(w, 'name context events')
        label(w['context'])
        for event in rows(w['events']):
            label(event)
        integer(display['allowed_over'], len(w['events']))
    results, combos = {}, {}
    if not 2 <= len(rows(doc['variants'])) <= 64:
        raise ValueError('supply a control and up to 63 variants')
    for key, variant in named(doc['variants']):
        fields(variant, 'name features runs')
        features = labels(variant['features'], True)
        signature = frozenset(features)
        if signature in combos:
            raise ValueError('feature combinations must be distinct')
        combos[signature] = key
        supplied = dict(named(variant['runs']))
        if set(supplied) - set(windows):
            raise ValueError('unknown comparison window')
        checked = {k: inspect_run(run, windows[k], specs) for k, run in supplied.items()}
        missing = [k for k in windows if k not in checked]
        incomplete = bool(missing) or any(r['unreviewed_cues'] for r in checked.values())
        failed = any(r['failed'] for r in checked.values())
        verdict = 'fails' if failed else 'unverified' if incomplete else 'meets_limits'
        costs = {'worst_gpu_p95_ms': max(r['gpu_p95_ms'] for r in checked.values()),
                 'peak_mib': max(r['peak_mib'] for r in checked.values()),
                 'worst_interval_ms': max(r['worst_display']['interval_ms'] for r in checked.values())}
        results[key] = {'features': features, 'windows': checked, 'missing_windows': missing,
                        'status': verdict, 'observed_costs': costs}
    base = combos.get(frozenset())
    if base is None or results[base]['missing_windows']:
        raise ValueError('supply a baseline with no added features and all windows')
    # Compare only within a matched trial. Never pool cold traversals and warm replays.
    pairs = []
    for k in windows:
        available = {key: item['windows'][k] for key, item in results.items() if k in item['windows']}
        ref = available[base]
        for run in available.values():
            run['mean_gpu_delta_ms'] = run['mean_gpu_ms'] - ref['mean_gpu_ms']
            run['mean_display_delta_ms'] = run['mean_display_ms'] - ref['mean_display_ms']
        for combo, joint in combos.items():
            if len(combo) != 2 or joint not in available:
                continue
            a, b = sorted(combo)
            left, right = [combos.get(frozenset([name])) for name in (a, b)]
            if left in available and right in available:
                ab, only_a, only_b = (available[key]['mean_gpu_delta_ms'] for key in (joint, left, right))
                pairs.append({'window': k, 'features': [a, b],
                              'second_after_first_ms': ab-only_a, 'first_after_second_ms': ab-only_b,
                              'interaction_ms': ab-only_a-only_b})
    eligible = [k for k, v in results.items() if v['status'] == 'meets_limits']
    frontier = [k for k in eligible if not any(dominates(results[j]['observed_costs'],
                                                        results[k]['observed_costs']) for j in eligible)]
    return {'decision': label(doc['decision']), 'baseline': base, 'gpu_p95_limit_ms': specs['gpu_p95_limit_ms'],
            'eligible': eligible, 'nondominated_on_observed_costs': frontier, 'variants': results,
            'paired_feature_effects': pairs,
            'scope': 'Provided measurements and cue reviews only. Compare like captures. '
                     'Differences do not establish causation, device coverage or unseen quality.'}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='See templates/render-choice.md')
    args = parser.parse_args()
    try:
        with args.input.open('rb') as f:
            raw = f.read(MAX_BYTES+1)
        if len(raw) > MAX_BYTES:
            raise ValueError('split matched traces above 16 MiB')
        report = compare(json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique))
        print(json.dumps(report, indent=2, allow_nan=False))
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        parser.error(str(exc))
    return 0 if report['eligible'] else 1


if __name__ == '__main__':
    sys.exit(main())
