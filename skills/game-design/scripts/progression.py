"""First purchase by period under cap, mandatory payment and optional recovery. Python 3.10+."""
import argparse
from collections import defaultdict
from fractions import Fraction
import json
from pathlib import Path


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError(f'duplicate field {key!r}')
        obj[key] = value
    return obj


def integer(value, name, low=0, high=10**6):
    if type(value) is not int or not low <= value <= high:
        raise ValueError(f'{name} must be an integer from {low} to {high}')
    return value


def schedule(d):
    fields = 'periods opening cap required price reserve income free_job'
    if not isinstance(d, dict) or set(d) != set(fields.split()):
        raise ValueError('expected exactly ' + fields)
    periods = integer(d['periods'], 'periods', 1, 120)
    cap = integer(d['cap'], 'cap', 1)
    opening = integer(d['opening'], 'opening', high=cap)
    cost = integer(d['required'], 'required')
    price = integer(d['price'], 'price', 1)
    reserve = integer(d['reserve'], 'reserve')
    rescue = d['free_job']
    if rescue is not None:
        integer(rescue, 'free_job', 1)
    if not isinstance(d['income'], list) or not 1 <= len(d['income']) <= 24:
        raise ValueError('supply 1 to 24 [income, weight] pairs')
    earnings = {}
    for pair in d['income']:
        if not isinstance(pair, list) or len(pair) != 2:
            raise ValueError('expected [income, weight]')
        amount = integer(pair[0], 'income amount')
        if amount in earnings:
            raise ValueError('combine weights for equal income amounts')
        earnings[amount] = integer(pair[1], 'weight', 1, 1000)
    total = sum(earnings.values())

    # All path weights at period t share denominator total**t. Absorbed paths
    # carry forward with all their weight. The two flags distinguish pending
    # recovery from ordinary saving and remember a prior payment failure.
    active = {(opening, False, False): 1}
    denominator = 1
    bought = blocked = ever_short = jobs = lost = work = 0
    bounds = {q: None for q in (10, 50, 90)}
    rows = []
    for t in range(1, periods + 1):
        denominator *= total
        bought *= total
        blocked *= total
        lost *= total
        jobs *= total
        ever_short *= total
        paths = defaultdict(int)
        new = 0
        for (stock, in_recovery, saw_short), mass in active.items():
            options = [(rescue, total)] if in_recovery else earnings.items()
            work += len(options)
            if work > 1_000_000:
                raise ValueError('too many state transitions, reduce periods or coarsen currency units')
            for gain, weight in options:
                count = mass * weight
                if in_recovery:
                    jobs += count
                credit = min(cap, stock + gain)
                lost += count * (stock + gain - credit)
                if credit < cost:
                    if not saw_short:
                        ever_short += count
                    if rescue is None:
                        blocked += count
                    else:
                        paths[credit, True, True] += count
                elif credit - cost >= price + reserve:
                    new += count
                else:
                    paths[credit - cost, False, saw_short] += count
        active = paths
        bought += new
        pending = sum(paths.values())
        if bought + blocked + pending != denominator:
            raise ArithmeticError('probability conservation failed')
        for q in bounds:
            if bounds[q] is None and bought * 100 >= denominator * q:
                bounds[q] = t
        rows.append({'period': t, 'first_purchase': new / denominator,
                     'purchased_by': bought / denominator, 'blocked_by': blocked / denominator,
                     'pending': pending / denominator})
    def exact(n):
        return str(Fraction(n, denominator))
    return {
        'periods': rows,
        'minimum_cap_to_pay_and_buy': cost + price + reserve,
        'cap_prevents_purchase': cap < cost + price + reserve,
        'purchase_period_all_starters': {f'p{q}': bounds[q] for q in bounds},
        'ever_short': ever_short / denominator,
        'mean_free_jobs': jobs / denominator,
        'mean_overflow_units': lost / denominator,
        'final_exact': {'purchased': exact(bought), 'blocked': exact(blocked),
                        'pending': exact(pending), 'ever_short': exact(ever_short)},
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path, help='See templates/balance-sheet.md')
    parser.add_argument('--cap', type=int, help='replace storage capacity for this run only')
    parser.add_argument('--free-job', type=int, help='set guaranteed recovery earnings for this run only')
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding='utf-8-sig'), object_pairs_hook=unique)
        if not isinstance(data, dict):
            raise ValueError('expected an object')
        if args.cap is not None:
            data['cap'] = args.cap
        if args.free_job is not None:
            data['free_job'] = args.free_job
        print(json.dumps(schedule(data), indent=2, allow_nan=False))
    except (OSError, ValueError, ArithmeticError, RecursionError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
