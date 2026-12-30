"""Illustrative project economics and fixed-horizon two-group binary estimates. Python 3.10+."""
import argparse
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
import json
import math
import re
from statistics import NormalDist


def amount(text):
    if not re.fullmatch(r'[+]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?', text):
        raise argparse.ArgumentTypeError('expected a nonnegative decimal')
    try:
        x = Decimal(text)
    except InvalidOperation:
        raise argparse.ArgumentTypeError('expected a plain decimal') from None
    if not x.is_finite() or x < 0 or x > 10**12 or abs(x.as_tuple().exponent) > 12:
        raise argparse.ArgumentTypeError('expected a finite nonnegative amount up to 1e12 with up to 12 decimals')
    return x


def probability(text):
    x = float(amount(text))
    if not math.isfinite(x) or not 0 < x < 1:
        raise argparse.ArgumentTypeError('probability must be strictly between 0 and 1')
    return x


def rate(text):
    x = amount(text)
    if x > 1:
        raise argparse.ArgumentTypeError('rate must be a fraction in [0,1]')
    return x


def count(text):
    if not re.fullmatch(r'[0-9]{1,13}', text):
        raise argparse.ArgumentTypeError('enter a nonnegative whole number')
    x = int(text)
    if not 0 <= x <= 10**12:
        raise argparse.ArgumentTypeError('use a whole count from 0 to 1e12')
    return x


def breakeven(price, fixed, fee, refunds, variable):
    # Ex-tax realized price, uniform refunds with fee reversal, variable cost per initial order.
    with localcontext() as ctx:
        ctx.prec = 72
        net = price * (1 - refunds) * (1 - fee)
        unit = net - variable
        if unit <= 0:
            required = None
        else:
            required = math.ceil(Fraction(fixed) / Fraction(unit))
        return {'expected_receipts_per_order': format(net, 'f'),
                'contribution_per_order': format(unit, 'f'),
                'initial_orders_to_cover_fixed_cost': required,
                'positive_contribution': unit > 0}


def wilson(x, n, z):
    p = x/n
    denominator = 1+z*z/n
    center = (p+z*z/(2*n))/denominator
    radius = z*math.sqrt(p*(1-p)/n+z*z/(4*n*n))/denominator
    return max(0.0, center-radius), min(1.0, center+radius)


def compare(a, na, b, nb):
    if not na or not nb or not 0 <= a <= na or not 0 <= b <= nb:
        raise ValueError('each group needs 0 <= successes <= total and total > 0')
    pa, pb = a/na, b/nb
    z = NormalDist().inv_cdf(0.975)
    la, ua = wilson(a, na, z)
    lb, ub = wilson(b, nb, z)
    diff = pb-pa
    # Newcombe's hybrid score (method 10), independent proportions, no continuity correction.
    low = diff - math.hypot(pb-lb, ua-pa)
    high = diff + math.hypot(ub-pb, pa-la)
    return {'a_rate': pa, 'b_rate': pb, 'difference_pp': 100*diff,
            'relative_change_fraction': diff/pa if pa else None,
            'difference_95pct_interval_pp': [max(-100, 100*low), min(100, 100*high)],
            'small_cell': min(a, na-a, b, nb-b) < 5}


def plan(baseline, alternative, power):
    if not 0 < baseline < 1 or not 0 < alternative < 1 or baseline == alternative:
        raise ValueError('use distinct interior baseline and alternative rates')
    if not 0.5 < power < 1:
        raise ValueError('use a planned power above 0.5 and below 1')
    mid = (baseline+alternative)/2
    z = NormalDist().inv_cdf
    a = z(0.975)*math.sqrt(2*mid*(1-mid))
    b = z(power)*math.sqrt(baseline*(1-baseline)+alternative*(1-alternative))
    n = math.ceil(((a+b)/(alternative-baseline))**2)
    if n > 10**12:
        raise ValueError('effect too small for this calculator')
    return {'approximate_per_arm': n, 'total_equal_allocation': 2*n,
            'power': power, 'alpha_two_sided': 0.05,
            'sparse_expected_counts': n*min(baseline, 1-baseline, alternative, 1-alternative) < 10}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_subparsers(dest='mode', required=True)
    p = modes.add_parser('breakeven', help='Realized ex-tax price and all costs in one currency')
    for key in ('price', 'fixed', 'variable'):
        p.add_argument('--'+key, type=amount, required=True)
    for key in ('fee', 'refunds'):
        p.add_argument('--'+key, type=rate, required=True)
    p = modes.add_parser('compare', help='Independent groups, use counts once per eligible unit')
    for key in ('a_success', 'a_total', 'b_success', 'b_total'):
        p.add_argument(key, type=count)
    p = modes.add_parser('plan', help='Approximate 1:1 binary experiment size at two-sided alpha .05')
    p.add_argument('baseline', type=probability)
    p.add_argument('alternative', type=probability)
    p.add_argument('--power', type=probability, default=0.8)
    a = parser.parse_args()
    try:
        if a.mode == 'breakeven':
            result = breakeven(a.price, a.fixed, a.fee, a.refunds, a.variable)
        elif a.mode == 'compare':
            result = compare(a.a_success, a.a_total, a.b_success, a.b_total)
        else:
            result = plan(a.baseline, a.alternative, a.power)
        print(json.dumps(result, allow_nan=False))
    except (ValueError, ArithmeticError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
