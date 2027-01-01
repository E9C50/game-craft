"""Tune one damage value to an exact hit count. Preserve a named set of matchup outcomes."""
import argparse
import csv
from decimal import Decimal, localcontext
from fractions import Fraction
import io
import json
from pathlib import Path
import sys

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
from balance import calculate, ceiling, combat, printable, value

MAX_DAMAGE = 10**12


def interval(row, hits, step):
    """Exact integer grid indices. Immune is represented by None."""
    hp = Fraction(value(row, 'target_hp', positive=True))
    armor = Fraction(value(row, 'flat_armor'))
    cap = MAX_DAMAGE // step
    if hits is None:
        return 1, min(cap, armor//step)
    low = ceiling((armor + hp/hits) / step)
    high = ceiling((armor + hp/(hits-1)) / step) - 1 if hits > 1 else cap
    return max(1, low), min(high, cap)


def outcome(row):
    per, hits, time, _, excess, status = combat(row)
    return {'damage': printable(value(row, 'damage')), 'effective': printable(per), 'hits': hits or None,
            'seconds': printable(time) if hits else None,
            'overkill': printable(excess) if hits else None, 'status': status}


def nearest(x, lo, hi):
    # Choose the lower value on an exact tie, keeping full decimal precision.
    k = x.numerator // x.denominator
    if x-k > Fraction(1, 2):
        k += 1
    return min(hi, max(lo, k))


def tune(text, row_id, hits, share=(), protect=(), increment='1'):
    if type(hits) is not int or not 1 <= hits <= 10**12:
        raise ValueError('choose 1 to 1000000000000 hits')
    step_dec = value({'step': increment}, 'step', positive=True)
    step = Fraction(step_dec)
    # Reuse the full schema, ID and numeric checks of the existing combat calculator.
    calculate('combat', io.StringIO(text, newline=''))
    rows = csv.DictReader(io.StringIO(text, newline=''), strict=True)
    data = {r['id'].strip(): r for r in rows}
    selected = [row_id, *share]
    chosen = set(selected)
    if len(chosen) != len(selected) or any(k not in data for k in selected):
        raise ValueError('choose distinct existing row and shared IDs')
    if not set(protect) <= set(share) or len(set(protect)) != len(protect):
        raise ValueError('protected IDs must be distinct members of the shared list')
    target = data[row_id]
    start = value(target, 'damage')
    if any(value(data[k], 'damage') != start for k in share):
        raise ValueError('all shared rows must start with the same damage')
    with localcontext() as ctx:
        ctx.prec = 60
        def amount(k):
            return printable(k * step_dec)

        def limits(lo, hi):
            return [amount(lo), amount(hi)] if lo <= hi else None

        lo, hi = interval(target, hits, step)
        report = {'row': row_id, 'requested_hits': hits, 'increment': printable(step_dec),
                  'target_damage_range': limits(lo, hi), 'protections': [],
                  'unchanged_rows_with_same_input_damage': [
                      k for k, r in data.items() if k not in chosen and value(r, 'damage') == start]}
        for k in protect:
            required = outcome(data[k])['hits']
            a, b = interval(data[k], required, step)
            report['protections'].append({'row': k, 'keep_hits': required, 'damage_range': limits(a, b)})
            lo, hi = max(lo, a), min(hi, b)
        report.update(feasible=lo <= hi, permitted_damage_range=limits(lo, hi))
        if lo > hi:
            report['reason'] = ('no_grid_point_for_target' if report['target_damage_range'] is None
                                else 'protected_outcomes_conflict')
            return report, None
        choice = nearest(Fraction(start)/step, lo, hi)
        candidate = amount(choice)
        value({'damage': candidate}, 'damage', positive=True)
        report['proposed_damage'] = candidate
        report['delta'] = printable(step_dec*choice - start)
        report['neighbors'] = [outcome(dict(target, damage=amount(k))) for k in [choice-1, choice, choice+1]
                               if 1 <= k <= MAX_DAMAGE//step]
        changes = []
        for key in selected:
            r = data[key]
            before = outcome(r)
            if step_dec*choice != start:
                r['damage'] = candidate
            after = outcome(r)
            if (key == row_id and after['hits'] != hits) or (key in protect and before['hits'] != after['hits']):
                raise ValueError('proposed damage failed forward simulation')
            changes.append({'id': key, 'before': before, 'after': after,
                            'immunity_changed': before['status'] != after['status']})
        report['comparisons'] = changes
        output = io.StringIO(newline='')
        writer = csv.DictWriter(output, fieldnames=rows.fieldnames, lineterminator='\n')
        writer.writeheader()
        writer.writerows(data.values())
        output.seek(0)
        calculate('combat', output)
        return report, output.getvalue()


def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('input', type=Path)
    p.add_argument('--row', required=True, help='Target matchup ID')
    p.add_argument('--hits', required=True, type=int, help='Exact hit count')
    p.add_argument('--step', default='1', help='Positive damage increment on a zero-based grid')
    p.add_argument('--share', action='append', default=[], help='Also change this known linked row')
    p.add_argument('--protect', action='append', default=[], help='Keep hit count or immunity in this shared row')
    p.add_argument('--output', '-o', type=Path, help='Optional new input-schema CSV, never overwrite')
    a = p.parse_args()
    try:
        with a.input.open('rb') as f:
            raw = f.read(16*1024*1024+1)
        if len(raw) > 16*1024*1024:
            raise ValueError('split combat exports above 16 MiB')
        result, content = tune(raw.decode('utf-8-sig'), a.row, a.hits, a.share, a.protect, a.step)
        result['written'] = False
        if a.output and content is not None:
            with a.output.open('x', encoding='utf-8', newline='') as f:
                f.write(content)
            result['written'] = True
        print(json.dumps(result, allow_nan=False, indent=2))
    except (OSError, ValueError, csv.Error, ArithmeticError) as exc:
        p.error(str(exc))
    return 0 if result['feasible'] else 1


if __name__ == '__main__':
    sys.exit(main())
