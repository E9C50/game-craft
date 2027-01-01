"""Exact first-target timing for free attempts or finite, uniform shops without replacement."""
import argparse
from decimal import Decimal, localcontext
from fractions import Fraction
import json
from math import comb
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from balance import value


def shown(ratio):
    with localcontext() as ctx:
        ctx.prec = 16
        x = Decimal(ratio.numerator) / Decimal(ratio.denominator)
        return {'exact': str(ratio), 'decimal': str(x)}


def integer(x, name, low, high):
    if type(x) is not int or not low <= x <= high:
        raise ValueError(f'{name} must be an integer from {low} to {high}')
    return x


def guarantee(chance, guarantee_on, per_session, misses=0):
    p = Fraction(value({'chance': chance}, 'chance'))
    if p > 1:
        raise ValueError('chance must lie in [0,1]')
    integer(guarantee_on, 'guarantee', 1, 256)
    integer(misses, 'misses', 0, guarantee_on-1)
    integer(per_session, 'attempts per session', 1, 10000)
    if p == 1 and misses:
        raise ValueError('a certain success cannot have previous misses')
    left = guarantee_on - misses
    remaining = Fraction(1)
    mean_attempts = mean_sessions = Fraction(0)
    quantiles, sessions = {}, []
    for i in range(1, left+1):
        # Tail-sum identities. Every surviving path consumes a new session at these boundaries.
        mean_attempts += remaining
        if (i-1) % per_session == 0:
            entering = remaining
            mean_sessions += remaining
        if i == left:
            at_guarantee = remaining
            remaining = Fraction(0)
        else:
            remaining *= 1-p
        for pct in (50, 90, 95):
            if 100*(1-remaining) >= pct and pct not in quantiles:
                quantiles[pct] = {'attempt': i, 'session': 1+(i-1)//per_session}
        if i % per_session == 0 or i == left:
            sessions.append({'session': len(sessions)+1, 'through_attempt': i,
                             'first_in_session': shown(entering-remaining), 'still_missing': shown(remaining)})
    return {'prior_misses': misses, 'guarantee_on': guarantee_on, 'remaining_attempt_limit': left,
            'per_session': per_session, 'chance_before_guarantee': shown(p),
            'reaches_guarantee': shown(at_guarantee), 'mean_new_attempts': shown(mean_attempts),
            'mean_new_sessions': shown(mean_sessions),
            'percentiles': {f'p{q}': v for q, v in quantiles.items()}, 'sessions': sessions,
            'scope': 'One selected target. Start a fresh session with the stated miss count. '
                     'Fixed independent chance until the inclusive guarantee. Stop on first success.'}


def pool(copies, targets, draws, removed_targets=0, removed_others=0, at_least=1):
    integer(copies, 'copies', 1, 1_000_000)
    integer(targets, 'targets', 0, copies)
    integer(removed_targets, 'removed targets', 0, targets)
    integer(removed_others, 'removed others', 0, copies-targets)
    n, k = copies-removed_targets-removed_others, targets-removed_targets
    integer(draws, 'draws', 1, min(n, 200))
    integer(at_least, 'required targets', 1, draws)
    denominator = comb(n, draws)
    counts = [comb(k, i)*comb(n-k, draws-i) for i in range(draws+1)]
    if sum(counts) != denominator:
        raise ValueError('hand counts do not reconcile')
    return {'copies_remaining': n, 'targets_remaining': k, 'draws': draws, 'at_least': at_least,
            'chance': shown(Fraction(sum(counts[at_least:]), denominator)),
            'mean_targets': shown(Fraction(draws*k, n)),
            'distribution': [{'targets': i, 'probability': shown(Fraction(c, denominator))}
                             for i, c in enumerate(counts)],
            'scope': 'One uniform draw without replacement from the remaining physical copies. '
                     'No tier roll, guaranteed slot or later refresh is included.'}


def main():
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest='mode', required=True)
    g = sub.add_parser('guarantee')
    g.add_argument('chance', help='Probability from 0 to 1')
    g.add_argument('--guarantee-on', type=int, required=True)
    g.add_argument('--per-session', type=int, required=True)
    g.add_argument('--misses', type=int, default=0)
    h = sub.add_parser('pool')
    h.add_argument('--copies', type=int, required=True)
    h.add_argument('--targets', type=int, required=True)
    h.add_argument('--draws', type=int, required=True)
    h.add_argument('--removed-targets', type=int, default=0)
    h.add_argument('--removed-others', type=int, default=0)
    h.add_argument('--at-least', type=int, default=1)
    args = vars(p.parse_args())
    try:
        fn = guarantee if args.pop('mode') == 'guarantee' else pool
        print(json.dumps(fn(**args), indent=2, allow_nan=False))
    except (ArithmeticError, ValueError) as exc:
        p.error(str(exc))


if __name__ == '__main__':
    main()
