"""Compare contact poses with action ticks and check declared first-contact counters."""
import argparse
import json
from pathlib import Path


def unique(pairs):
    data = {}
    for key, value in pairs:
        if key in data:
            raise ValueError(f'duplicate key {key!r}')
        data[key] = value
    return data


def keys(item, names):
    if not isinstance(item, dict) or set(item) != set(names.split()):
        raise ValueError('expected exactly these fields: ' + names)


def token(name):
    if not isinstance(name, str) or not name.strip() or len(name) > 80:
        raise ValueError('supply a short non-empty ID or pose name')
    return name


def number(n, label, low=0, high=100000):
    if type(n) is not int or not low <= n <= high:
        raise ValueError(f'{label} must be an integer in [{low}, {high}]')
    return n


def motion(item, hz):
    keys(item, 'id startup active recovery hitstop poses')
    name = token(item['id'])
    first = number(item['startup'], 'startup')
    end = first + number(item['active'], 'active', 1)
    total = end + number(item['recovery'], 'recovery')
    freeze = number(item['hitstop'], 'hitstop')
    if not isinstance(item['poses'], list) or not item['poses']:
        raise ValueError(name + ': need one or more poses')
    tick, errors = 0, []
    for pose in item['poses']:
        if not isinstance(pose, list) or len(pose) != 3 or type(pose[2]) is not bool:
            raise ValueError('a pose must be [name, ticks, true or false]')
        label, hold, live = pose
        token(label)
        stop = tick + number(hold, 'hold', 1)
        overlap = max(0, min(end, stop) - max(first, tick))
        if overlap != (hold if live else 0):
            errors.append(f'{label} [{tick},{stop}) misrepresents active [{first},{end})')
        tick = stop
    if tick != total:
        errors.append(f'pose duration {tick} differs from action duration {total}')
    return {'id': name, 'active_half_open': [first, end], 'action_ticks': total,
            'whiff_ms': round(1000*total/hz, 3),
            'one_hit_ms': round(1000*(total+freeze)/hz, 3), 'errors': errors}


def exchange(item, moves, hz):
    keys(item, 'threat reply cue travel latency guard_delay guard_ticks reply_lock stun')
    threat, reply = token(item['threat']), token(item['reply'])
    if threat not in moves or reply not in moves:
        raise ValueError('unknown threat or reply')
    for k in item.keys() - {'threat', 'reply'}:
        number(item[k], k, int(k in ('guard_ticks', 'stun')))
    contact = moves[threat]['active_half_open'][0] + item['travel']
    # A physical press on t protects [t + latency + delay, t + latency + delay + length).
    last = contact - item['latency'] - item['guard_delay']
    first = max(item['cue'], last - item['guard_ticks'] + 1)
    count = max(0, last - first + 1)
    # Both locks start on contact. Equal hitstop pauses both clocks.
    margin = item['stun'] - item['reply_lock'] - moves[reply]['active_half_open'][0]
    errors = []
    if not count:
        errors.append('no legal press on or after the cue')
    if margin == 0:
        errors.append('tie at recovery, no strict punish')
    if margin < 0:
        errors.append('reply arrives after recovery')
    return {'threat': threat, 'reply': reply, 'contact_tick': contact,
            'press_inclusive': [first, last] if count else None, 'press_count': count,
            'cue_to_last_ms': round(1000*(last-item['cue'])/hz, 3) if count else None,
            'punish_margin_ticks': margin, 'errors': errors}


def analyze(data):
    keys(data, 'tick_hz moves counters')
    hz = number(data['tick_hz'], 'tick_hz', 1, 1000)
    if not isinstance(data['moves'], list) or not data['moves'] or not isinstance(data['counters'], list):
        raise ValueError('supply a nonempty moves array and a counters array')
    moves = {}
    for item in data['moves']:
        result = motion(item, hz)
        if result['id'] in moves:
            raise ValueError('duplicate move ID')
        moves[result['id']] = result
    checks = [exchange(x, moves, hz) for x in data['counters']]
    ok = not any(row['errors'] for row in [*moves.values(), *checks])
    return {'ok': ok, 'tick_hz': hz, 'moves': list(moves.values()), 'counters': checks}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('sheet', type=Path)
    args = parser.parse_args()
    try:
        report = analyze(json.loads(args.sheet.read_text(encoding='utf-8-sig'), object_pairs_hook=unique))
    except (OSError, ValueError, RecursionError) as error:
        parser.error(str(error))
    print(json.dumps(report, indent=2))
    return 0 if report['ok'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
