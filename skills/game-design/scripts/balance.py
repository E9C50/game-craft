"""Deterministic combat, inventory and independent drop checks. Python 3.10+."""
import argparse
import csv
import re
from decimal import Decimal, InvalidOperation, localcontext
from fractions import Fraction
from pathlib import Path
import sys


class InvalidRow(ValueError):
    pass


def value(row, field, *, positive=False, whole=False):
    text = row[field].strip()
    if not re.fullmatch(r'[+-]?(?:[0-9]+(?:\.[0-9]*)?|\.[0-9]+)(?:[eE][+-]?[0-9]+)?', text):
        raise InvalidRow(f'{field} requires a plain decimal number')
    try:
        x = Decimal(text)
    except InvalidOperation:
        raise InvalidRow(f'{field} requires a number') from None
    if not x.is_finite() or x < 0 or (positive and x == 0):
        raise InvalidRow(f'{field} must be finite and ' + ('positive' if positive else 'nonnegative'))
    if len(x.as_tuple().digits) > 16 or abs(x.as_tuple().exponent) > 12 or x > 10**12:
        raise InvalidRow(f'{field} exceeds the supported input precision or range')
    if whole and x != x.to_integral_value():
        raise InvalidRow(f'{field} must be an integer')
    return x


def printable(x):
    if isinstance(x, Decimal):
        if not x:
            return '0'
        # Keep nonzero extreme tails without creating enormous CSV cells.
        return format(x.normalize(), 'E' if x.adjusted() < -12 else 'f')
    return str(x)


def ceiling(x):
    return -(-x.numerator // x.denominator)


def combat(row):
    hp = value(row, 'target_hp', positive=True)
    damage = value(row, 'damage', positive=True)
    armor = value(row, 'flat_armor')
    first = value(row, 'first_hit_s')
    interval = value(row, 'interval_s', positive=True)
    per_hit = max(Decimal(0), damage - armor)
    if not per_hit:
        return [0, '', '', 0, '', 'immune']
    hits = ceiling(Fraction(hp) / Fraction(per_hit))
    return [per_hit, hits, first + (hits - 1) * interval, per_hit / interval,
            hits * per_hit - hp, 'ok']


def economy(row):
    opening = value(row, 'opening')
    earned = value(row, 'earned')
    required = value(row, 'required')
    price = value(row, 'optional_price')
    reserve = value(row, 'reserve')
    cap = value(row, 'cap') if row['cap'].strip() else None
    if cap is not None and (opening > cap or reserve > cap):
        raise InvalidRow('opening and reserve must fit the cap')
    credited = opening + earned
    overflow = max(credited - cap, Decimal(0)) if cap is not None else Decimal(0)
    available = credited - overflow
    # An unaffordable mandatory action is blocked. No partial debit or optional purchase follows.
    if available < required:
        return [overflow, 0, 0, available, required - available, 'blocked']
    after = available - required
    buy = price if price and after - price >= reserve else Decimal(0)
    status = 'below_reserve' if after < reserve else ('deferred' if price and not buy else 'ok')
    return [overflow, required, buy, after - buy, 0, status]


def loot(row):
    p = value(row, 'chance')
    if p > 1:
        raise InvalidRow('chance must be a probability in [0,1]')
    n = int(value(row, 'attempts', whole=True))
    cap = int(value(row, 'guarantee_on', positive=True, whole=True)) if row['guarantee_on'].strip() else None
    if n > 10**7 or (cap and cap > 10**7):
        raise InvalidRow('maximum attempt or guarantee is 10000000')
    # One series from a fresh counter until the first success, fixed p before any guarantee.
    q = 1 - p
    miss = Decimal(0) if cap and n >= cap else (q ** n if n else Decimal(1))
    if p:
        mean = (1 - q ** cap) / p if cap else 1 / p
    else:
        mean = cap if cap else 'infinite'
    return [1 - miss, miss, mean]


MODES = {
    'combat': ('id target_hp damage flat_armor first_hit_s interval_s',
               'damage_per_hit hits_to_kill time_to_kill_s sustained_dps overkill status', combat),
    'economy': ('id opening earned required optional_price reserve cap',
                'overflow paid_required paid_optional closing shortfall status', economy),
    'loot': ('id chance attempts guarantee_on',
             'p_first_by_n p_miss_after_n mean_attempts_to_first', loot),
}


def calculate(mode, stream):
    inputs, outputs, evaluate = MODES[mode]
    reader = csv.DictReader(stream, strict=True)
    fields = inputs.split()
    if sorted(reader.fieldnames or []) != sorted(fields):
        raise InvalidRow('expected exactly these columns: ' + ','.join(fields))
    result = [fields + outputs.split()]
    ids = set()
    with localcontext() as ctx:
        ctx.prec = 60
        # Worst nonzero tail is (1e-12) ** 10_000_000.
        ctx.Emin = -130_000_000
        ctx.Emax = 130_000_000
        for record in reader:
            try:
                if None in record or None in record.values():
                    raise InvalidRow('wrong number of cells')
                key = record['id'].strip()
                if not key or key in ids or key[0] in '=+-@' or not key.isprintable():
                    raise InvalidRow('expected a unique, plain-text id')
                ids.add(key)
                computed = evaluate(record)
                # Export normalized numbers only, never formulas from a source workbook.
                data = [key] + [printable(Decimal(record[k])) if record[k].strip() else '' for k in fields[1:]]
                result.append(data + [printable(x) for x in computed])
            except InvalidRow as error:
                raise InvalidRow(f'line {reader.line_num}: {error}') from error
    if not ids:
        raise InvalidRow('supply at least one row')
    return result


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('mode', choices=MODES)
    parser.add_argument('input', type=Path, help='UTF-8 CSV. See templates/balance-sheet.md')
    parser.add_argument('-o', '--output', type=Path, help='Write a NEW UTF-8 CSV. Default: stdout')
    args = parser.parse_args()
    try:
        with args.input.open(encoding='utf-8-sig', newline='') as f:
            rows = calculate(args.mode, f)
        if args.output:
            with args.output.open('x', encoding='utf-8', newline='') as f:
                csv.writer(f, lineterminator='\n').writerows(rows)
        else:
            if hasattr(sys.stdout, 'reconfigure'):
                sys.stdout.reconfigure(encoding='utf-8')
            csv.writer(sys.stdout, lineterminator='\n').writerows(rows)
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        parser.error(str(exc))


if __name__ == '__main__':
    main()
