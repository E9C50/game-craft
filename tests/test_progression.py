"""Check the economy tool against independent path enumeration and worked game decisions."""
from fractions import Fraction as F
import itertools
import json
import math
import unittest

from test_tools import load, SK, cli

progression = load('progression', 'design')
sample = SK / 'game-design' / 'examples' / 'salvage.json'


def enumerate_paths(data):
    """Expand even unused rolls. Never merge a state. Small integer weights only."""
    rolls = [x for x, weight in data['income'] for _ in range(weight)]
    turns = data['periods']
    first = [0] * turns
    blocked = [0] * turns
    ever = jobs = lost = 0
    for outcomes in itertools.product(rolls, repeat=turns):
        funds = data['opening']
        debt = seen = False
        for i, amount in enumerate(outcomes):
            if debt:
                amount = data['free_job']
                jobs += 1
            funds += amount
            if funds > data['cap']:
                lost += funds - data['cap']
                funds = data['cap']
            if funds < data['required']:
                if not seen:
                    ever += 1
                    seen = True
                if data['free_job'] is None:
                    blocked[i] += 1
                    break
                debt = True
                continue
            debt = False
            funds -= data['required']
            if funds - data['price'] >= data['reserve']:
                first[i] += 1
                break
    return first, blocked, ever, jobs, lost, len(rolls) ** turns


class Purchase(unittest.TestCase):
    def setUp(self):
        self.d = json.loads(sample.read_text(encoding='utf8'))

    def test_fixture_and_cli_override(self):
        before = sample.read_bytes()
        default = json.loads(cli(progression, sample))
        new = json.loads(cli(progression, sample, '--free-job', 8))
        self.assertEqual(sample.read_bytes(), before)
        self.assertEqual(default['final_exact'], dict(purchased='45/64', blocked='1/4', pending='3/64', ever_short='1/4'))
        self.assertEqual(new['final_exact'], dict(purchased='57/64', blocked='0', pending='7/64', ever_short='1/4'))
        self.assertEqual(new['mean_free_jobs'], 0.25)
        for r in (default, new):
            self.assertEqual(r['purchase_period_all_starters'], {'p10': 2, 'p50': 2, 'p90': None})
            self.assertEqual(r['periods'][1]['first_purchase'], 9/16)

    def test_exhaustive_against_unmerged_paths(self):
        # Vary the bottleneck, opening, payouts and rescue policy. Repeated shortages
        # and asymmetric path weights exercise the denominator on absorbed states.
        for cap, opening, bill, rescue, income in itertools.product(
                (3, 4, 7), (0, 2), (0, 2, 5), (None, 1, 3), ([[0, 1], [3, 2]], [[1, 2], [6, 1]])):
            d = dict(self.d, periods=5, cap=cap, opening=opening, required=bill,
                     price=2, reserve=1, free_job=rescue, income=income)
            with self.subTest(data=d):
                result = progression.schedule(d)
                first, blocked, ever, jobs, lost, n = enumerate_paths(d)
                total = stuck = 0
                for i, row in enumerate(result['periods']):
                    total += first[i]
                    stuck += blocked[i]
                    self.assertEqual(row['first_purchase'], first[i]/n)
                    self.assertEqual(row['blocked_by'], stuck/n)
                    self.assertEqual(row['purchased_by'], total/n)
                    self.assertEqual(row['pending'], (n - total - stuck) / n)
                self.assertEqual(F(result['final_exact']['purchased']), F(total, n))
                self.assertEqual(F(result['final_exact']['ever_short']), F(ever, n))
                self.assertEqual(result['mean_free_jobs'], jobs / n)
                self.assertEqual(result['mean_overflow_units'], lost / n)
                for q in (10, 50, 90):
                    target = (q * n + 99) // 100
                    observed = next((t for t in range(1, 6) if sum(first[:t]) >= target), None)
                    self.assertEqual(result['purchase_period_all_starters'][f'p{q}'], observed)

    def test_capacity_feasibility_boundary(self):
        for cap in (16, 17, 18):
            result = progression.schedule(dict(self.d, cap=cap, income=[[40, 1]]))
            self.assertEqual(result['cap_prevents_purchase'], cap < 17)
            self.assertEqual(result['periods'][0]['purchased_by'], int(cap >= 17))
            self.assertEqual(result['minimum_cap_to_pay_and_buy'], 17)
        self.assertEqual(json.loads(cli(progression, sample, '--cap', '16'))['final_exact']['purchased'], '0')

    def test_cap_is_necessary_but_not_sufficient(self):
        result = progression.schedule(dict(self.d, income=[[4, 1]], periods=120))
        self.assertFalse(result['cap_prevents_purchase'])
        self.assertEqual(result['final_exact']['pending'], '1')
        self.assertEqual(result['purchase_period_all_starters']['p10'], None)

    def test_terminal_paths_do_not_keep_earning(self):
        data = dict(self.d, income=[[100, 1]], periods=120)
        result = progression.schedule(data)
        self.assertEqual(result['mean_overflow_units'], 80)
        self.assertEqual(result['periods'][1]['first_purchase'], 0)
        self.assertEqual(result['periods'][-1]['purchased_by'], 1)

    def test_repeated_rescue_has_one_shortage_flag(self):
        data = dict(self.d, required=6, free_job=2, income=[[0, 1]], periods=5)
        result = progression.schedule(data)
        self.assertEqual(result['mean_free_jobs'], 3)
        self.assertEqual(result['final_exact']['ever_short'], '1')
        self.assertEqual(result['final_exact']['pending'], '1')
        self.assertEqual(result['final_exact']['blocked'], '0')

    def test_weight_rescaling(self):
        a = progression.schedule(dict(self.d, periods=20, free_job=3))
        b = progression.schedule(dict(self.d, periods=20, free_job=3, income=[[12, 300], [2, 100]]))
        self.assertEqual(a, b)

    def test_protected_inputs(self):
        for key, item in [('cap', 0), ('cap', True), ('opening', -1), ('opening', 21),
                          ('required', 1.0), ('price', 0), ('periods', 0), ('periods', 121),
                          ('reserve', False), ('income', []), ('income', [[0, 1], [0, 2]]),
                          ('income', [[1, 0]]), ('income', [[0, True]]), ('income', ['ab']),
                          ('income', [[1, 2, 3]]), ('free_job', 0), ('free_job', -1), ('new', 1)]:
            with self.subTest(k=key, v=item), self.assertRaises(ValueError):
                progression.schedule({**self.d, key: item})
        with self.assertRaises(ValueError):
            json.loads('{"cap": 6, "cap": 10}', object_pairs_hook=progression.unique)
        cli(progression, sample, '--free-job', 0, error=True)


class DecisionChecks(unittest.TestCase):
    def test_counter_loop_is_indifferent_and_uniform_mix_is_exploitable(self):
        payoff = [(0, 2, -1), (-2, 0, 1), (1, -1, 0)]
        def outcomes(mix):
            return [sum(a*b for a, b in zip(mix, row)) for row in payoff]
        self.assertEqual(outcomes([F(1, 4), F(1, 4), F(1, 2)]), [0, 0, 0])
        self.assertEqual(outcomes([F(1, 3)] * 3), [F(1, 3), -F(1, 3), 0])
        table = [[2, 3], [1, 4]]
        self.assertEqual(max(map(min, table)), min(map(max, zip(*table))))
        self.assertTrue(all(a > b for a, b in [(table[0][0], table[1][0]), (table[1][1], table[0][1])]))

    def test_skiff_has_a_real_choice_only_when_the_second_site_closes(self):
        # At five beats and one charge, two blind searches force the return boost.
        def prize(scanned, rich_first, closed):
            beats, charge, cargo = 5, 1, 0
            if scanned:
                beats -= 1
                charge -= 1
            beats -= 2
            if scanned or rich_first:
                cargo = 2
            elif not closed:
                beats -= 2
                cargo = 2
            if beats < 2:
                self.assertGreaterEqual(charge, 1)
                charge -= 1
                beats -= 1
            else:
                beats -= 2
            self.assertGreaterEqual(beats, 0)
            return cargo + (charge if cargo else 0)
        for closed in [True, False]:
            self.assertEqual([prize(True, rich, closed) for rich in [False, True]], [2, 2])
            self.assertEqual([prize(False, rich, closed) for rich in [False, True]], [0 if closed else 2, 3])

    def test_probability_mass_and_gate(self):
        miss = F(1)
        mass = []
        for p in [F(1, 10), F(1, 5), F(2, 5), F(1)]:
            mass.append(miss * p)
            miss *= 1 - p
        self.assertEqual(mass, [F(1, 10), F(18, 100), F(288, 1000), F(432, 1000)])
        self.assertEqual(sum(i*p for i, p in enumerate(mass, 1)), F(3052, 1000))
        self.assertEqual([n for n in range(1, 170) if math.ceil(169/n) == 5], list(range(34, 43)))
        self.assertEqual(sum(F(4, n) for n in range(1, 5)), F(25, 3))

    def test_rate_reversal_is_preserved_with_stratification(self):
        a = [(72, 90), (2, 10)]
        b = [(9, 10), (27, 90)]
        pooled = [F(sum(x for x, _ in arm), sum(n for _, n in arm)) for arm in (a, b)]
        adjusted = [sum(F(x, n) for x, n in arm)/2 for arm in (a, b)]
        self.assertEqual(pooled, [F(74, 100), F(36, 100)])
        self.assertEqual(adjusted, [F(1, 2), F(3, 5)])
