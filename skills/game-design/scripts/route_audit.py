"""Audit permanent ability gates, optional branches and checkpoint reloads in a directed map."""
import argparse
from collections import defaultdict, deque
import json
from pathlib import Path
import re


ID = re.compile(r'[A-Za-z0-9][A-Za-z0-9_.-]{0,63}')


def unique(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f'duplicate key {key!r}')
        result[key] = value
    return result


def fields(obj, required, optional, label):
    if not isinstance(obj, dict):
        raise ValueError(f'{label} must be an object')
    missing, extra = required - obj.keys(), obj.keys() - required - optional
    if missing or extra:
        raise ValueError(f'{label}: missing {sorted(missing)}, unknown {sorted(extra)}')


def ids(values, label):
    if not isinstance(values, list) or any(not isinstance(s, str) or not ID.fullmatch(s) for s in values):
        raise ValueError(f'{label} needs a list of short IDs')
    if len(set(values)) != len(values):
        raise ValueError(f'{label} contains a repeated ID')
    return frozenset(values)


def compile_graph(data):
    fields(data, {'rooms', 'start', 'goal', 'edges'},
           {'initial', 'must_have', 'checkpoints', 'side_rooms'}, 'map')
    rooms = ids(data['rooms'], 'rooms')

    def room(x):
        if not isinstance(x, str) or x not in rooms:
            raise ValueError(f'unknown room {x!r}')
        return x

    start, goal = room(data['start']), room(data['goal'])
    if start == goal:
        raise ValueError('start and goal must be different')
    initial = ids(data.get('initial', []), 'initial')
    required = ids(data.get('must_have', []), 'must_have')
    checks = ids(data.get('checkpoints', []), 'checkpoints') | {start}
    side = ids(data.get('side_rooms', []), 'side_rooms')
    if (checks | side) - rooms or {start, goal} & side or goal in checks:
        raise ValueError('invalid side room or checkpoint')
    if not isinstance(data['edges'], list) or not data['edges']:
        raise ValueError('edges must be a nonempty list')
    routes = defaultdict(list)
    available, used, seen = set(initial), set(required), set()
    for i, edge in enumerate(data['edges']):
        fields(edge, {'from', 'to'}, {'needs', 'gives', 'both'}, f'edge {i}')
        a, b = room(edge['from']), room(edge['to'])
        need = ids(edge.get('needs', []), 'needs')
        give = ids(edge.get('gives', []), 'gives')
        both = edge.get('both', False)
        if type(both) is not bool or (both and give):
            raise ValueError(f'edge {i}: both must be boolean and grants require one-way edges')
        if a == goal or (both and b == goal):
            raise ValueError('the goal is terminal')
        available.update(give)
        used.update(need)
        for origin, dest in ([(a, b), (b, a)] if both else [(a, b)]):
            key = (origin, dest, need, give)
            if key in seen:
                raise ValueError(f'duplicate transition at edge {i}')
            seen.add(key)
            routes[origin].append((dest, need, give))
    if used - available:
        raise ValueError(f'flags without a source: {sorted(used-available)}')
    return rooms, (start, initial, start), goal, required, checks, side, routes


def closure(seed, reverse):
    reached, queue = set(seed), deque(seed)
    while queue:
        for node in reverse.get(queue.popleft(), ()):
            if node not in reached:
                reached.add(node)
                queue.append(node)
    return reached


def trace(parent, node):
    path = []
    while node is not None:
        prev, kind = parent[node]
        place, flags, _ = node
        additions = flags if prev is None else flags - prev[1]
        step = {'room': place, 'via': kind}
        if additions:
            step['gain'] = sorted(additions)
        path.append(step)
        node = prev
    return path[::-1]


def shortest(start, goal, forward, excluded):
    parent, queue = {start: (None, 'start')}, deque([start])
    while queue:
        node = queue.popleft()
        if node[0] == goal:
            return trace(parent, node)
        for dest in forward.get(node, ()):
            if dest not in parent and dest[0] not in excluded:
                parent[dest] = (node, 'walk')
                queue.append(dest)
    return None


def analyze(data, limit=50000):
    rooms, start, goal, required, checks, side, routes = compile_graph(data)
    parents, queue = {start: (None, 'start')}, deque([start])
    walk, back, all_back = defaultdict(list), defaultdict(list), defaultdict(list)
    goals, edge_count = [], 0
    while queue:
        node = queue.popleft()
        here, flags, save = node
        if here == goal:
            goals.append(node)
            continue
        moves = []
        for dest, needs, grant in routes.get(here, ()):
            if needs <= flags:
                target = (dest, flags | grant, dest if dest in checks else save)
                moves.append((target, 'walk'))
        if here != save:
            moves.append(((save, flags, save), 'reload'))
        for target, kind in moves:
            edge_count += 1
            if edge_count > 500000:
                raise ValueError('transition limit reached, split the map')
            all_back[target].append(node)
            if kind == 'walk':
                walk[node].append(target)
                back[target].append(node)
            if target in parents:
                continue
            if len(parents) >= limit:
                raise ValueError('state limit reached, no partial verdict, split the map')
            parents[target] = (node, kind)
            queue.append(target)
    valid_goals = [n for n in goals if required <= n[1]]
    walkable = closure(valid_goals, back)
    recoverable = closure(valid_goals, all_back)
    broken = [n for n in parents if n not in recoverable]
    stranded = [n for n in parents if n in recoverable and n not in walkable]
    bypass = [n for n in goals if not required <= n[1]]
    walked = closure([start], walk)
    unseen = sorted(rooms - {n[0] for n in walked})
    normal = shortest(start, goal, walk, set())
    direct = shortest(start, goal, walk, side)

    def finding(nodes):
        result = {'states': len(nodes)}
        if nodes:
            # Prefer a witness at the trap over a list of all upstream states.
            n = next((n for n in nodes if not walk.get(n)), nodes[0])
            result.update(path=trace(parents, n), flags=sorted(n[1]), checkpoint=n[2])
        return result

    return {'ok': bool(direct and not (unseen or broken or stranded or bypass)),
            'states': len(parents), 'transitions': edge_count, 'unreachable_on_foot': unseen,
            'shortest_walk': normal, 'walk_without_side_rooms': direct,
            'cannot_finish': finding(broken), 'requires_reload': finding(stranded),
            'missing_required_at_goal': finding(bypass)}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('map', type=Path)
    args = parser.parse_args()
    try:
        raw = args.map.read_text(encoding='utf-8-sig')
        report = analyze(json.loads(raw, object_pairs_hook=unique))
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
