"""Summarize one level and one build from an authorized, pseudonymous CSV export."""
import argparse
import csv
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re
from collections import Counter, defaultdict


COLUMNS = 'event_id unit arm event utc'.split()
EVENTS = {'enter', 'start', 'cue', 'fail', 'exit', 'crash', 'clear'}
TOKEN = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}')


def utc(text):
    if not re.fullmatch(r'\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d{1,6})?Z', text):
        raise ValueError('use UTC timestamps such as 2026-01-03T12:00:00Z')
    try:
        return datetime.fromisoformat(text[:-1]).replace(tzinfo=timezone.utc)
    except ValueError:
        raise ValueError('invalid calendar date or time') from None


def parse_events(stream):
    reader = csv.DictReader(stream, strict=True)
    if sorted(reader.fieldnames or []) != sorted(COLUMNS):
        raise ValueError('expected exactly these columns: ' + ','.join(COLUMNS))
    seen, groups = {}, defaultdict(list)
    duplicates = 0
    for row in reader:
        line = reader.line_num
        if None in row or None in row.values():
            raise ValueError(f'line {line}: wrong number of cells')
        key, unit, arm, event, stamp = (row[k].strip() for k in COLUMNS)
        if not all(TOKEN.fullmatch(x) for x in (key, unit, arm)):
            raise ValueError(f'line {line}: use short pseudonymous tokens for IDs and arm')
        if event not in EVENTS:
            raise ValueError(f'line {line}: unknown event')
        try:
            time = utc(stamp)
        except ValueError as error:
            raise ValueError(f'line {line}: {error}') from error
        entry = (unit, arm, event, time)
        if key in seen:
            if entry != seen[key]:
                raise ValueError(f'line {line}: conflicting duplicate event ID')
            duplicates += 1
            continue
        seen[key] = entry
        groups[unit].append((time, line, arm, event))
    if not groups:
        raise ValueError('supply at least one eligible entry')
    return groups, duplicates


def summarize_unit(events, end):
    """Times are ordered, with file order as the tie break. Stop at the first clear."""
    counts = Counter(mature=1)
    active = False
    first_outcome = None
    for time, line, _, kind in events[1:]:
        if time >= end:
            break
        if kind == 'start':
            if active:
                counts['incomplete_attempts'] += 1
            active = True
            counts['attempts'] += 1
            if first_outcome == 'fail':
                counts['retried_after_first_fail'] = 1
            continue
        if not active:
            raise ValueError(f'line {line}: cue or outcome without a matching attempt start')
        if kind == 'cue':
            counts['saw_cue'] = 1
            continue
        active = False
        if counts['attempts'] == 1:
            first_outcome = kind
        if kind == 'crash':
            counts['crashed'] = 1
        if kind == 'clear':
            counts['cleared'] = 1
            break
    counts['incomplete_attempts'] += int(active)
    counts['started'] = int(counts['attempts'] > 0)
    counts['first_clear'] = int(first_outcome == 'clear')
    counts['first_fail'] = int(first_outcome == 'fail')
    counts['first_unresolved'] = int(counts['started'] and first_outcome is None)
    counts['cleared_after_first_fail'] = int(first_outcome == 'fail' and counts['cleared'])
    counts['clear_without_cue'] = int(counts['cleared'] and not counts['saw_cue'])
    return counts


def ratio(n, d):
    return n/d if d else None


def summary(c):
    result = {key: c[key] for key in (
        'entered mature pending started attempts saw_cue first_clear first_fail '
        'first_unresolved retried_after_first_fail cleared_after_first_fail cleared '
        'crashed clear_without_cue incomplete_attempts').split()}
    result.update(
        no_start=c['mature']-c['started'],
        first_clear_per_starter=ratio(c['first_clear'], c['started']),
        retry_per_first_failure=ratio(c['retried_after_first_fail'], c['first_fail']),
        completion_per_mature_entry=ratio(c['cleared'], c['mature']),
    )
    return result


def analyze(stream, snapshot, hours=24, lag_hours=0):
    if not 1 <= hours <= 87600 or not 0 <= lag_hours <= 87600:
        raise ValueError('horizon must be 1–87600 hours, lag 0–87600 hours')
    cutoff = snapshot - timedelta(hours=lag_hours)
    groups, duplicates = parse_events(stream)
    by_arm = defaultdict(Counter)
    excluded = 0
    for rows in groups.values():
        rows.sort()
        start, line, arm, kind = rows[0]
        if kind != 'enter' or sum(row[3] == 'enter' for row in rows) != 1:
            raise ValueError(f'line {line}: need exactly one initial enter per unit')
        if any(row[2] != arm for row in rows):
            raise ValueError(f'line {line}: assignment changed within one unit')
        if start > snapshot:
            excluded += 1
            continue
        counts = by_arm[arm]
        counts['entered'] += 1
        end = start + timedelta(hours=hours)
        if end > cutoff:
            counts['pending'] += 1
            continue
        counts.update(summarize_unit(rows, end))
    return {'as_of_utc': snapshot.isoformat(), 'hours': hours, 'lag_hours': lag_hours,
            'duplicate_events_ignored': duplicates, 'entries_after_snapshot': excluded,
            'arms': {arm: summary(c) for arm, c in sorted(by_arm.items())}}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='See examples/level-flow.csv and templates/level-flow.md')
    parser.add_argument('--as-of', required=True, type=utc, help='UTC snapshot ending in Z')
    parser.add_argument('--hours', type=int, default=24, help='Follow-up horizon from playable entry')
    parser.add_argument('--lag-hours', type=int, default=0, help='Ingestion delay allowance')
    args = parser.parse_args()
    try:
        with args.input.open(encoding='utf-8-sig', newline='') as f:
            result = analyze(f, args.as_of, args.hours, args.lag_hours)
        print(json.dumps(result, allow_nan=False, indent=2))
    except (OSError, ValueError, ArithmeticError, csv.Error) as error:
        parser.error(str(error))


if __name__ == '__main__':
    main()
