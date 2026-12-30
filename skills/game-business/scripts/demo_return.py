"""Summarize observations of skill transfer and voluntary replay in a single demo build."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


EVENTS = {'enter', 'unlock', 'required_use', 'guided_use', 'free_use', 'retry',
          'finish', 'choice', 'rematch', 'leave', 'crash'}
ONCE = {'enter', 'unlock', 'finish', 'choice'}


def unique(pairs):
    row = {}
    for key, value in pairs:
        if key in row:
            raise ValueError('repeated JSON field')
        row[key] = value
    return row


def seconds(n, low=0):
    if type(n) is not int or not low <= n <= 31536000:
        raise ValueError(f'expected whole seconds from {low} through 31536000')
    return n


def parse(row):
    if not isinstance(row, dict) or set(row) != {'unit', 'seconds', 'events'}:
        raise ValueError('each entry needs unit, seconds and events')
    key = row['unit']
    if not isinstance(key, str) or not re.fullmatch(r'[a-zA-Z0-9_-]{1,40}', key):
        raise ValueError('use short anonymous unit IDs')
    observed = seconds(row['seconds'])
    stream = row['events']
    if not isinstance(stream, list) or not stream or stream[0] != [0, 'enter']:
        raise ValueError('start each record with enter at zero')
    previous, first = 0, {}
    for pair in stream:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError('events are [elapsed seconds, event name]')
        time, event = pair
        if not isinstance(event, str) or event not in EVENTS:
            raise ValueError('unknown event')
        if not previous <= seconds(time) <= observed:
            raise ValueError('event time out of order or outside observation')
        if 'leave' in first or 'crash' in first:
            raise ValueError('events after a terminal outcome')
        if event in ONCE and event in first:
            raise ValueError('repeated milestone')
        if event.endswith('_use') and 'unlock' not in first:
            raise ValueError('use before unlock')
        if event == 'choice' and 'finish' not in first:
            raise ValueError('choice before finish')
        if event == 'rematch' and 'choice' not in first:
            raise ValueError('rematch without an offered choice')
        if 'finish' in first and event in {'unlock','free_use','required_use','guided_use','retry'}:
            raise ValueError('pre-finish action after completion')
        first.setdefault(event, time)
        previous = time
    return key, observed, first


def summarize(rows, finish=900, transfer=180, replay=120):
    if not isinstance(rows, list) or not rows:
        raise ValueError('supply at least one record')
    # Exposures use separate clocks. Even an early success waits for the whole window.
    metrics = [('finish', 'enter', 'finish', finish), ('crash', 'enter', 'crash', finish),
               ('free_use', 'unlock', 'free_use', transfer), ('rematch', 'choice', 'rematch', replay)]
    counts = {name: Counter() for name, *_ in metrics}
    for *_, horizon in metrics:
        seconds(horizon, 1)
    seen, totals = set(), Counter()
    for i, row in enumerate(rows, 1):
        try:
            key, observed, first = parse(row)
        except ValueError as error:
            raise ValueError(f'record {i}: {error}') from error
        if key in seen:
            raise ValueError(f'record {i}: duplicate unit')
        seen.add(key)
        totals.update(first.keys())
        for name, start, target, horizon in metrics:
            if start not in first:
                continue
            c = counts[name]
            end = first[start] + horizon
            if observed < end:
                c['pending'] += 1
                continue
            c['eligible'] += 1
            if target in first and first[start] <= first[target] < end:
                c['yes'] += 1
    report = {}
    for name, start, target, horizon in metrics:
        c = counts[name]
        n, d = c['yes'], c['eligible']
        report[name] = {'from': start, 'seconds': horizon, 'yes': n, 'eligible': d,
                        'pending': c['pending'], 'not_exposed': len(seen)-d-c['pending'],
                        'fraction': n/d if d else None}
    return {'records': len(seen), 'observed_units_by_event': {k: totals[k] for k in sorted(EVENTS)},
            'finished_without_choice_observed': totals['finish']-totals['choice'], 'windows': report}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('data', type=Path)
    for name, default in [('finish', 900), ('transfer', 180), ('replay', 120)]:
        parser.add_argument('--' + name, type=int, default=default, metavar='SECONDS')
    args = parser.parse_args()
    try:
        rows = json.loads(args.data.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        report = summarize(rows, args.finish, args.transfer, args.replay)
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
