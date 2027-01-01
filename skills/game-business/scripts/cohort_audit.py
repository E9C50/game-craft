"""Exact-day return by arm from a pseudonymous, timestamped event export."""
import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timedelta, timezone
import json
from pathlib import Path
import re

COLUMNS = 'event_id unit arm session event utc received_utc'.split()
EVENTS = {'enter', 'open', 'play', 'claim', 'retry', 'crash', 'opt_out'}
TOKEN = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}')
DAY = timedelta(days=1)
COUNTS = ('mature', 'pending', 'opened', 'played', 'claim_without_play',
          'retry_without_play', 'opened_without_play', 'crashed', 'opted_out',
          'play_from_earlier_session', 'opened_sessions', 'playing_sessions')


def utc(text):
    if not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:[0-9]{2}:[0-9]{2}(?:\.[0-9]{1,6})?Z', text):
        raise ValueError('use UTC such as 2026-01-03T12:00:00Z')
    try:
        return datetime.fromisoformat(text[:-1]).replace(tzinfo=timezone.utc)
    except ValueError as exc:
        raise ValueError('invalid calendar time') from exc


def read_events(stream, snapshot):
    reader = csv.DictReader(stream, strict=True)
    if sorted(reader.fieldnames or []) != sorted(COLUMNS):
        raise ValueError('expected exactly these columns: ' + ','.join(COLUMNS))
    seen = {}
    duplicate = later = 0
    for n, row in enumerate(reader, 1):
        if n > 500_000:
            raise ValueError('split above 500000 events by unit, preserving whole histories')
        line = reader.line_num
        if None in row or None in row.values():
            raise ValueError(f'line {line}: wrong number of cells')
        key, user, arm, session, kind, time, received = (row[k].strip() for k in COLUMNS)
        if not all(TOKEN.fullmatch(x) for x in (key, user, arm, session)):
            raise ValueError(f'line {line}: use short pseudonymous tokens for IDs and arm')
        if kind not in EVENTS:
            raise ValueError(f'line {line}: unknown event')
        try:
            time, received = utc(time), utc(received)
        except ValueError as exc:
            raise ValueError(f'line {line}: {exc}') from exc
        if time > received:
            raise ValueError(f'line {line}: receipt precedes the event')
        if received > snapshot:
            later += 1
            continue
        value = (user, arm, session, kind, time)
        if key in seen:
            if value != seen[key][0]:
                raise ValueError(f'line {line}: conflicting duplicate event ID')
            duplicate += 1
            if received >= seen[key][1]:
                continue
        seen[key] = (value, received, line)
    groups = defaultdict(list)
    if not seen:
        raise ValueError('no events available at this snapshot')
    for (user, arm, session, kind, time), received, line in seen.values():
        groups[user].append((time, line, session, arm, kind, received))
    return groups, duplicate, later


def history(rows):
    initial = [r for r in rows if r[4] == 'enter']
    if len(initial) != 1:
        raise ValueError(f'line {rows[0][1]}: need exactly one initial enter for each unit')
    anchor, _, original, arm, _, _ = initial[0]
    starts = {}
    for time, line, session, group, kind, _ in rows:
        if group != arm:
            raise ValueError(f'line {line}: changed assignment')
        if time < anchor:
            raise ValueError(f'line {line}: event before entry')
        if kind in ('open', 'enter'):
            if session in starts:
                raise ValueError(f'line {line}: repeated start of the same session')
            starts[session] = time
    for time, line, session, _, _, _ in rows:
        if session not in starts or time < starts[session]:
            raise ValueError(f'line {line}: missing or late session start')
    return anchor, original, arm, starts


def day_result(c):
    obj = {k: c[k] for k in COUNTS}
    obj['entered'] = c['mature'] + c['pending']
    for field in ('opened', 'played', 'crashed', 'opted_out'):
        obj[field+'_rate'] = c[field]/c['mature'] if c['mature'] else None
    obj['played_per_opened'] = c['played']/c['opened'] if c['opened'] else None
    return obj


def analyze(stream, snapshot, days=(1, 7), clock='elapsed', lag_hours=0):
    if clock not in ('elapsed', 'utc') or snapshot.tzinfo != timezone.utc:
        raise ValueError('choose elapsed or utc days and supply a UTC snapshot')
    if type(lag_hours) is not int or not 0 <= lag_hours <= 87600:
        raise ValueError('use a lag allowance of 0 to 87600 hours')
    if (not 1 <= len(days) <= 32 or any(type(d) is not int or not 1 <= d <= 3650 for d in days)
            or len(days) != len(set(days))):
        raise ValueError('supply 1 to 32 distinct day numbers in [1,3650]')
    lag = timedelta(hours=lag_hours)
    cutoff = snapshot - lag
    groups, duplicates, later = read_events(stream, snapshot)
    totals = defaultdict(lambda: {day: Counter() for day in sorted(days)})
    late = 0
    for rows in groups.values():
        anchor, original, arm, starts = history(rows)
        if clock == 'utc':
            anchor = anchor.replace(hour=0, minute=0, second=0, microsecond=0)
        late += sum(received-time > lag for time, _, _, _, _, received in rows)
        if len(totals) >= 1000 and arm not in totals:
            raise ValueError('split above 1000 arms')
        for day, count in totals[arm].items():
            start = anchor + day*DAY
            end = start + DAY
            if end > cutoff:
                count['pending'] += 1
                continue
            count['mature'] += 1
            new_sessions, playing = set(), set()
            events, flags = set(), set()
            for time, _, session, _, kind, _ in rows:
                if not start <= time < end:
                    continue
                if kind in ('crash', 'opt_out'):
                    flags.add(kind)
                if session == original or starts[session] < start:
                    if kind == 'play':
                        flags.add('carry')
                    continue
                new_sessions.add(session)
                events.add(kind)
                if kind == 'play':
                    playing.add(session)
            count['opened_sessions'] += len(new_sessions)
            count['playing_sessions'] += len(playing)
            count['opened'] += bool(new_sessions)
            count['played'] += bool(playing)
            count['opened_without_play'] += bool(new_sessions and not playing)
            count['claim_without_play'] += 'claim' in events and not playing
            count['retry_without_play'] += 'retry' in events and not playing
            count['play_from_earlier_session'] += 'carry' in flags
            count['crashed'] += 'crash' in flags
            count['opted_out'] += 'opt_out' in flags
    return {'as_of_utc': snapshot.isoformat(), 'maturity_cutoff_utc': cutoff.isoformat(),
            'clock': clock, 'lag_hours': lag_hours, 'units': len(groups),
            'receipts_after_snapshot': later, 'duplicate_events_ignored': duplicates,
            'arrivals_beyond_lag': late,
            'arms': {a: {f'D{d}': day_result(c) for d, c in rows.items()}
                     for a, rows in sorted(totals.items())},
            'scope': 'Exact day only. Opening and qualifying play must both occur in the window '
                     'and in the same new session. Rates are descriptive.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path, help='See templates/cohort-return.md')
    p.add_argument('--as-of', required=True, type=utc, help='Snapshot in UTC ending in Z')
    p.add_argument('--days', type=int, nargs='+', default=[1, 7])
    p.add_argument('--clock', choices=['elapsed', 'utc'], default='elapsed')
    p.add_argument('--lag-hours', type=int, default=0, help='Delay maturity by this many hours')
    a = p.parse_args()
    try:
        with a.input.open(encoding='utf-8-sig', newline='') as f:
            report = analyze(f, a.as_of, a.days, a.clock, a.lag_hours)
        print(json.dumps(report, indent=2, allow_nan=False))
    except (ValueError, csv.Error, OSError, ArithmeticError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
