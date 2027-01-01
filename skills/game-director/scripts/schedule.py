"""Forecast named delivery options on separate owners' half-hour calendars."""
import argparse
from bisect import bisect_left
from datetime import datetime, timedelta
import heapq
import json
import math
from pathlib import Path
import re

HALF = timedelta(minutes=30)
MAX_BYTES = 4*1024*1024


def unique(pairs):
    result = {}
    for k, v in pairs:
        if k in result:
            raise ValueError(f'duplicate field {k!r}')
        result[k] = v
    return result


def fields(obj, required, optional=()):
    if (not isinstance(obj, dict) or not set(required) <= set(obj)
            or set(obj) - set(required) - set(optional)):
        raise ValueError('expected fields ' + ', '.join(required) + ' with optional ' + ', '.join(optional))


def token(s):
    if not isinstance(s, str) or not re.fullmatch(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,79}', s):
        raise ValueError('use short owner and task IDs')
    return s


def items(seq, name, cap=500, lo=1):
    if not isinstance(seq, list) or not lo <= len(seq) <= cap:
        raise ValueError(f'{name} must contain {lo} to {cap} items')
    return seq


def ids(values, name, lo=0):
    seq = [token(x) for x in items(values, name, lo=lo)]
    if len(set(seq)) != len(seq):
        raise ValueError(f'duplicate {name}')
    return seq


def slots(n, lo=0):
    if (type(n) not in (int, float) or not math.isfinite(n) or not lo <= n <= 10000
            or int(n*2) != n*2):
        raise ValueError('use hours in half-hour steps, positive for tasks')
    return int(n*2)


def timestamp(s):
    if not isinstance(s, str) or not re.fullmatch(r'[0-9]{4}-[0-9]{2}-[0-9]{2}T[0-9]{2}:(00|30)', s):
        raise ValueError('use a shared project clock with YYYY-MM-DDTHH:00 or :30')
    return datetime.fromisoformat(s)


def display(t):
    return t.isoformat(timespec='minutes') if t else None


def calendar(shifts):
    used, available, reserve = set(), [], []
    for row in items(shifts, 'shifts', 1000):
        start, end, blocked = items(row, 'shift', 3, 3)
        a, b = timestamp(start), timestamp(end)
        n, tail = (b-a)//HALF, slots(blocked)
        if not 0 < n <= 48 or tail > n:
            raise ValueError('shift must be positive, at most 24 hours, with reserve inside it')
        for i in range(n):
            t = a + i*HALF
            if t in used:
                raise ValueError('overlapping shifts for one owner')
            used.add(t)
            (available if i < n-tail else reserve).append(t)
    return sorted(available), sorted(reserve)


def dependencies(tasks, targets):
    pending, active = list(targets), set()
    while pending:
        key = pending.pop()
        if key not in tasks:
            raise ValueError('unknown task ' + key)
        if key not in active:
            pending.extend(tasks[key]['after'])
            active.add(key)
    return active


def ordering(tasks, active):
    # Stable topological priority, followed by earliest available slots for each owner.
    pending, followers = {}, {key: [] for key in active}
    for key in active:
        pending[key] = len(tasks[key]['after'])
        for parent in tasks[key]['after']:
            followers[parent].append(key)
    queue = [(tasks[k]['priority'], k) for k in active if not pending[k]]
    heapq.heapify(queue)
    ordered = []
    while queue:
        _, key = heapq.heappop(queue)
        ordered.append(key)
        for child in followers[key]:
            pending[child] -= 1
            if not pending[child]:
                heapq.heappush(queue, (tasks[child]['priority'], child))
    if len(ordered) != len(active):
        raise ValueError('task dependency cycle')
    return ordered


def parse(data):
    fields(data, ['calendars', 'tasks', 'options'])
    calendars = data['calendars']
    if not isinstance(calendars, dict) or not 1 <= len(calendars) <= 64:
        raise ValueError('use 1 to 64 calendars')
    people = {}
    total = 0
    for k, v in calendars.items():
        people[token(k)] = calendar(v)
        total += sum(map(len, people[k]))
        if total > 200_000:
            raise ValueError('split plans above 200000 half-hour slots')
    tasks = {}
    for priority, task in enumerate(items(data['tasks'], 'tasks')):
        fields(task, ['id', 'owner', 'hours', 'after'], ['ready'])
        key, owner = token(task['id']), token(task['owner'])
        if key in tasks or owner not in people:
            raise ValueError('duplicate task or unknown owner')
        lo, hi = [slots(n, .5) for n in items(task['hours'], 'hours', 2, 2)]
        if lo > hi:
            raise ValueError('reversed work estimate')
        tasks[key] = {'owner': owner, 'optimistic': lo, 'conservative': hi, 'priority': priority,
                      'after': ids(task['after'], 'dependencies'),
                      'ready': timestamp(task['ready']) if 'ready' in task else datetime.min}
    dependencies(tasks, tasks)
    ordering(tasks, set(tasks))
    options = {}
    for step in items(data['options'], 'options', 16):
        fields(step, ['id', 'deliver', 'deadline'])
        key = token(step['id'])
        if key in options:
            raise ValueError('duplicate delivery option')
        active = dependencies(tasks, ids(step['deliver'], 'delivery targets', 1))
        options[key] = (timestamp(step['deadline']), ordering(tasks, active))
    return people, tasks, options


def blocks(booked):
    intervals = []
    for start in booked:
        if intervals and intervals[-1][1] == start:
            intervals[-1][1] += HALF
        else:
            intervals.append([start, start+HALF])
    return [[display(a), display(b)] for a, b in intervals]


def forecast(people, tasks, order, deadline, case):
    free = {k: a[:bisect_left(a, deadline)] for k, (a, _) in people.items()}
    supply = {k: len(v) for k, v in free.items()}
    load = {k: 0 for k in people}
    finish, rows = {}, []
    for key in order:
        task = tasks[key]
        owner, effort = task['owner'], task[case]
        load[owner] += effort
        missing = [k for k in task['after'] if finish[k] is None]
        release = None if missing else max([task['ready']] + [finish[k] for k in task['after']])
        booked = []
        if release is not None:
            start = bisect_left(free[owner], release)
            booked = free[owner][start:start+effort]
            del free[owner][start:start+effort]
        done = len(booked) == effort
        finish[key] = booked[-1] + HALF if done else None
        rows.append({'task': key, 'owner': owner, 'hours': effort/2, 'blocked_by': missing,
                     'earliest_after_dependencies': display(release) if release != datetime.min else None,
                     'blocks': blocks(booked), 'finish': display(finish[key]),
                     'unscheduled_hours': (effort-len(booked))/2})
    totals = {k: {'available_hours': supply[k]/2, 'reserved_hours': bisect_left(v[1], deadline)/2,
                  'required_hours': load[k]/2, 'margin_before_dependencies': (supply[k]-load[k])/2,
                  'idle_hours': len(free[k])/2,
                  'unscheduled_hours': (load[k]-supply[k]+len(free[k]))/2}
              for k, v in people.items()}
    misses = [k for k in order if finish[k] is None]
    deficient = [k for k in people if load[k] > supply[k]]
    return {'scheduled_by_deadline': not misses, 'finish': display(max(finish.values())) if not misses else None,
            'owners_below_required_hours': deficient, 'unfinished_tasks': misses,
            'owners': totals, 'tasks': rows}


def analyze(data):
    people, tasks, options = parse(data)
    results = {}
    for key, (deadline, order) in options.items():
        cases = {name: forecast(people, tasks, order, deadline, name)
                 for name in ('optimistic', 'conservative')}
        results[key] = {'deadline': display(deadline), 'omitted_tasks': [t for t in tasks if t not in order],
                        **cases}
    return {'options': results,
            'scope': 'Independent alternatives. Stable dependency order, then first free half-hour slots. '
                     'A successful schedule is a witness. An unsuccessful search alone does not prove infeasibility.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path, help='See templates/delivery-calendar.md')
    args = p.parse_args()
    try:
        with args.input.open('rb') as f:
            raw = f.read(MAX_BYTES+1)
        if len(raw) > MAX_BYTES:
            raise ValueError('split plans above 4 MiB')
        result = analyze(json.loads(raw.decode('utf-8-sig'), object_pairs_hook=unique))
        print(json.dumps(result, indent=2, allow_nan=False))
    except (ValueError, ArithmeticError, RecursionError, OSError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
