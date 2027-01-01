"""Independent forward checks for exact breakpoints and reward distributions."""
import csv
from fractions import Fraction as F
import io
import itertools
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

from test_tools import EX, load

combat = load('combat_tune', 'design')
odds = load('reward_odds', 'design')
source = (EX/'combat.csv').read_text('utf8')
HEADER = source.splitlines()[0] + '\n'


def exact(x):
    return F(x['exact'])


class CombatTuning(unittest.TestCase):
    def test_smallest_buff_changes_only_selected_field(self):
        report, csv_text = combat.tune(source, 'baseline', 4)
        self.assertEqual(report['target_damage_range'], ['29', '37'])
        self.assertEqual(report['proposed_damage'], '29')
        self.assertEqual(report['unchanged_rows_with_same_input_damage'], ['armored'])
        self.assertEqual(csv_text, source.replace('baseline,100,24,', 'baseline,100,29,'))
        self.assertEqual([row['hits'] for row in report['neighbors']], [5, 4, 4])
        self.assertEqual(report['comparisons'][0]['after']['seconds'], '1.7')
        self.assertEqual(report['comparisons'][0]['before']['seconds'], '2.2')

    def test_linked_immunity_and_incompatible_protection(self):
        result, updated = combat.tune(source, 'baseline', 4, ['armored'])
        change = result['comparisons'][1]
        self.assertTrue(change['immunity_changed'])
        self.assertEqual(change['after']['hits'], 20)
        self.assertIn('armored,100,29,24', updated)
        result, updated = combat.tune(source, 'baseline', 4, ['armored'], ['armored'])
        self.assertFalse(result['feasible'])
        self.assertEqual(result['reason'], 'protected_outcomes_conflict')
        self.assertIsNone(updated)

    def test_protection_narrows_the_allowed_interval(self):
        text = HEADER+'a,100,44,4,0,1\nb,67,44,0,0,1\n'
        report, _ = combat.tune(text, 'a', 4, ['b'], ['b'])
        self.assertEqual(report['permitted_damage_range'], ['34', '37'])
        self.assertEqual(report['proposed_damage'], '37')
        self.assertFalse(report['comparisons'][1]['immunity_changed'])

    def test_one_hit_and_stable_no_op(self):
        r, _ = combat.tune(source, 'baseline', 1)
        self.assertEqual(r['proposed_damage'], '104')
        self.assertEqual(r['comparisons'][0]['after']['seconds'], '0.2')
        r, new = combat.tune(source, 'baseline', 5)
        self.assertEqual(r['delta'], '0')
        self.assertEqual(new, source)

    def test_no_grid_point_with_fractional_alternative(self):
        rows = HEADER+'a,1,0.5,0,0,1\n'
        result, csv_text = combat.tune(rows, 'a', 3)
        self.assertIsNone(csv_text)
        self.assertEqual(result['reason'], 'no_grid_point_for_target')
        result, _ = combat.tune(rows, 'a', 3, increment='.01')
        self.assertEqual(result['target_damage_range'], ['0.34', '0.49'])
        self.assertEqual(result['proposed_damage'], '0.49')

    def test_order_quotes_and_precision(self):
        text = ('damage,id,target_hp,flat_armor,interval_s,first_hit_s\r\n'
                '24,"test,1",100,4,0.500,0.2\r\n24,b,100,24,0.5000,2.00e-1\r\n')
        result, out = combat.tune(text, 'test,1', 4)
        self.assertEqual(out, text.replace('\r', '').replace('24,"test', '29,"test'))
        self.assertEqual(result['proposed_damage'], '29')

    def test_brute_force_decimal_intervals(self):
        rng = random.Random(162)
        for _ in range(360):
            hp, armor = rng.randrange(1, 200), rng.randrange(0, 50)
            start = rng.randrange(1, 260)
            step = rng.choice([1, 2, 5, 10, 20])
            hits = rng.randint(1, 20)
            text = HEADER + f'a,{hp/10},{start/10},{armor/10},0,1\n'
            r, updated = combat.tune(text, 'a', hits, increment=str(step/10))
            possible = [d for d in range(step, 301, step) if d > armor
                        and (hp+d-armor-1)//(d-armor) == hits]
            self.assertEqual(r['feasible'], bool(possible))
            if possible:
                pick = min(possible, key=lambda d: (abs(d-start), d))
                self.assertEqual(F(r['proposed_damage']), F(pick, 10))
                self.assertEqual(F(next(csv.DictReader(io.StringIO(updated)))['damage']), F(pick, 10))

    def test_bad_input_never_exports(self):
        for options in [dict(protect=['armored']), dict(share=['small_buff']),
                        dict(share=['baseline']), dict(increment='0'), dict(share=['missing'])]:
            with self.assertRaises(ValueError):
                combat.tune(source, 'baseline', 4, **options)
        for text in [source+source, source.replace('baseline', '=bad'),
                     source.replace('baseline,100', 'baseline,NaN')]:
            with self.assertRaises(ValueError):
                combat.tune(text, 'baseline', 4)

    def test_cli_new_file_and_no_overwrite(self):
        with tempfile.TemporaryDirectory() as tmp:
            src, dst = Path(tmp)/'original.csv', Path(tmp)/'new.csv'
            src.write_bytes(source.encode('utf8'))
            def call(path, *extra):
                return subprocess.run([sys.executable, '-B', '-I', '-S', combat.__file__, str(src),
                                       '--row', 'baseline', '--hits', '4', '-o', str(path), *extra],
                                      capture_output=True, text=True, timeout=15)
            conflict = call(dst, '--share', 'armored', '--protect', 'armored')
            self.assertEqual(conflict.returncode, 1)
            self.assertFalse(dst.exists())
            self.assertEqual(call(src).returncode, 2)
            self.assertEqual(src.read_bytes(), source.encode('utf8'))
            ok = call(dst)
            self.assertTrue(json.loads(ok.stdout)['written'])
            saved = dst.read_bytes()
            self.assertEqual(call(dst, '--share', 'armored').returncode, 2)
            self.assertEqual(dst.read_bytes(), saved)
            self.assertEqual(saved.decode(), combat.tune(source, 'baseline', 4)[1])


class RewardOdds(unittest.TestCase):
    def test_free_session_examples(self):
        for chance, cap, attempts, sessions in [('.1', 10, '6.513215599', '3.42800821'),
                                                  ('.20', 6, '3.68928', '2.0496')]:
            r = odds.guarantee(chance, cap, 2)
            self.assertEqual(exact(r['mean_new_attempts']), F(attempts))
            self.assertEqual(exact(r['mean_new_sessions']), F(sessions))
            self.assertNotEqual(F(attempts)/2, F(sessions))
        self.assertEqual(r['percentiles']['p50'], {'attempt': 4, 'session': 2})

    def test_count_restoration_and_partial_final_session(self):
        r = odds.guarantee('0.2', 6, 2, 1)
        self.assertEqual(r['remaining_attempt_limit'], 5)
        self.assertEqual(exact(r['reaches_guarantee']), F(4, 5)**4)
        self.assertEqual(r['sessions'][-1]['through_attempt'], 5)
        self.assertEqual(exact(r['sessions'][-1]['first_in_session']), F(4, 5)**4)

    def test_direct_mass_enumeration(self):
        for p, cap, chunk in itertools.product(['0', '.1', '.5', '.93', '1'], range(1, 12), [1, 2, 5, 18]):
            r = odds.guarantee(p, cap, chunk)
            mass = [(1-F(p))**(t-1)*(F(p) if t < cap else 1) for t in range(1, cap+1)]
            self.assertEqual(sum(mass), 1)
            self.assertEqual(exact(r['mean_new_attempts']), sum(m*t for t, m in enumerate(mass, 1)))
            self.assertEqual(exact(r['mean_new_sessions']), sum(m*(1+t//chunk) for t, m in enumerate(mass)))
            self.assertEqual(sum(exact(s['first_in_session']) for s in r['sessions']), 1)
            self.assertEqual(exact(r['reaches_guarantee']), mass[-1])
            for q in (50, 90, 95):
                k = r['percentiles'][f'p{q}']['attempt']
                self.assertLess(sum(mass[:k-1]), F(q, 100))
                self.assertGreaterEqual(sum(mass[:k]), F(q, 100))

    def test_fixed_total_and_actual_purchase_differ(self):
        a, b, c = odds.pool(50, 10, 5), odds.pool(50, 10, 5, 5), odds.pool(50, 5, 5)
        self.assertEqual(b['copies_remaining'], 45)
        self.assertEqual([f'{float(exact(r["chance"])):.2%}' for r in (a, b, c)],
                         ['68.94%', '46.14%', '42.34%'])
        self.assertEqual(exact(b['chance']), 1-F(math.comb(40, 5), math.comb(45, 5)))

    def test_all_small_hands(self):
        for n in range(1, 10):
            for useful in range(n+1):
                for hand in range(1, n+1):
                    counts = [sum(x < useful for x in cards) for cards in itertools.combinations(range(n), hand)]
                    for target in {1, hand}:
                        d = odds.pool(n, useful, hand, at_least=target)
                        self.assertEqual(exact(d['chance']), F(sum(c >= target for c in counts), len(counts)))
                        self.assertEqual(exact(d['mean_targets']), F(sum(counts), len(counts)))
                        for item in d['distribution']:
                            self.assertEqual(exact(item['probability']), F(counts.count(item['targets']), len(counts)))

    def test_extreme_valid_inputs(self):
        p = odds.guarantee('.000000000001', 256, 256)
        self.assertEqual(exact(p['mean_new_sessions']), 1)
        self.assertTrue(json.dumps(p))
        r = odds.pool(1_000_000, 200, 200, at_least=200)
        self.assertGreater(exact(r['chance']), 0)
        self.assertLess(float(r['chance']['decimal']), 1e-100)

    def test_bad_probability_or_inventory(self):
        for params in [('1.1', 2, 1), ('1', 3, 1, 1), ('0', 3, 0), ('.9', 5, 2, 5),
                       ('nan', 9, 3), ('0', 300, 1)]:
            with self.assertRaises(ValueError):
                odds.guarantee(*params)
        for params in [(10, 11, 1), (10, 5, 6, 5), (10, 1, 1, 2), (3, 2, 2, 0, 2),
                       (50, 10, 1, 0, 0, 2), (5, 1, 0)]:
            with self.assertRaises(ValueError):
                odds.pool(*params)
