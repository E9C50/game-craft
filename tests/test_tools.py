"""Behavioral checks against the shipped CLI implementations, including boundary cases."""
import contextlib
import csv
from decimal import Decimal as D
import importlib.util
import io
import itertools
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
SK = ROOT / 'skills'
EX = SK / 'game-design' / 'examples'


def load(name, skill):
    path = SK / ('game-' + skill) / 'scripts' / (name + '.py')
    spec = importlib.util.spec_from_file_location(name, path)
    item = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(item)
    return item


balance = load('balance', 'design')
flow = load('level_flow', 'design')
art = load('art_budget', 'art')
biz = load('decision_math', 'business')


def cli(module, *args, error=False):
    out, err = io.StringIO(), io.StringIO()
    argv = [module.__file__, *map(str, args)]
    with patch.object(sys, 'argv', argv), contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
        try:
            module.main()
        except SystemExit as exc:
            if error and exc.code == 2 and 'error:' in err.getvalue() and not out.getvalue():
                return err.getvalue()
            raise AssertionError(f'{argv!r}: {err.getvalue()}') from exc
    if error or err.getvalue():
        raise AssertionError(f'Unexpected result: {argv!r}, {out.getvalue()}, {err.getvalue()}')
    return out.getvalue()


def single(mode, cells, header=None):
    fields = header or balance.MODES[mode][0].replace(' ', ',')
    answer = balance.calculate(mode, io.StringIO(fields + '\n' + cells + '\n'))
    return dict(zip(*answer, strict=True))


class Balance(unittest.TestCase):
    def sample(self, mode):
        rows = cli(balance, mode, EX / (mode + '.csv'))
        return {row['id']: row for row in csv.DictReader(io.StringIO(rows))}

    def test_armored_breakpoint(self):
        rows = self.sample('combat')
        expected = [('baseline', '5', '2.2', '40'), ('small_buff', '5', '2.2', '42'),
                    ('threshold', '4', '1.7', '50'), ('armored', '', '', '0')]
        for key, hits, elapsed, rate in expected:
            self.assertEqual([rows[key][k] for k in ('hits_to_kill', 'time_to_kill_s', 'sustained_dps')],
                             [hits, elapsed, rate])
        self.assertEqual(rows['armored']['status'], 'immune')

    def test_target_only_change(self):
        for hp, count in ((79, 4), (80, 4), (81, 5), (20, 1), (21, 2)):
            r = single('combat', f'a,{hp},24,4,0.2,0.5')
            self.assertEqual(int(r['hits_to_kill']), count)
            self.assertEqual(D(r['time_to_kill_s']), D('0.2') + D('0.5')*(count-1))
            self.assertEqual(D(r['overkill']), count*20-hp)

    def test_decimal_threshold_and_contact(self):
        r = single('combat', 'a,0.3,0.3,0.2,0,0.05')
        self.assertEqual((r['hits_to_kill'], r['overkill'], r['time_to_kill_s']), ('3', '0', '0.1'))
        self.assertEqual(single('combat', 'a,1,3,0,0,1')['time_to_kill_s'], '0')

    def test_reordered_columns_quoted_id(self):
        r = single('combat', '4,1,0,0.2,"unit, extra",1',
                   'target_hp,damage,flat_armor,first_hit_s,id,interval_s')
        self.assertEqual((r['id'], r['hits_to_kill']), ('unit, extra', '4'))

    def test_damage_covers_but_one_less_fails(self):
        for hp, d, a in itertools.product((1, 2, 20, 81, 100, 151), (1, 2, 10, 24, 29), (0, 1, 4, 25)):
            r = single('combat', f't,{hp},{d},{a},0,1')
            if d <= a:
                self.assertEqual(r['status'], 'immune')
            else:
                hits = int(r['hits_to_kill'])
                self.assertLess((hits-1)*(d-a), hp)
                self.assertGreaterEqual(hits*(d-a), hp)

    def test_inventory_examples(self):
        rows = self.sample('economy')
        for name, values in {'first_trip': ('deferred','8','0','0'), 'second_trip': ('ok','6','0','0'),
                             'overflow': ('ok','6','9','0'), 'shortfall': ('blocked','3','0','1')}.items():
            self.assertEqual(tuple(rows[name][k] for k in ('status','closing','overflow','shortfall')), values)

    def test_reserve_and_required_have_distinct_priority(self):
        for opening, status, close in [(2,'blocked',2),(4,'below_reserve',0),(6,'below_reserve',2),
                                       (7,'deferred',3),(16,'deferred',12),(17,'ok',3)]:
            r = single('economy', f'a,{opening},0,4,10,3,')
            self.assertEqual((r['status'], int(r['closing'])), (status, close))

    def test_inventory_conservation(self):
        for opening, earned, pay, cap in itertools.product(range(6), (0, 2, 7), (0, 4, 10), ('', 5, 10)):
            r = single('economy', f'a,{opening},{earned},{pay},2,2,{cap}')
            self.assertEqual(sum(int(r[k]) for k in ('closing','overflow','paid_required','paid_optional')),
                             opening+earned)
            if r['shortfall'] != '0':
                self.assertEqual((r['paid_required'], r['paid_optional']), ('0','0'))
            if r['paid_optional'] != '0':
                self.assertGreaterEqual(int(r['closing']), 2)

    def test_zero_inventory_cap(self):
        r = single('economy', 'zero,0,10,0,0,0,0')
        self.assertEqual((r['closing'], r['overflow'], r['status']), ('0', '10', 'ok'))

    def test_independent_drop_and_guarantee(self):
        rows = self.sample('loot')
        self.assertAlmostEqual(float(rows['five_percent']['p_miss_after_n']), .95**20)
        self.assertEqual(rows['five_percent']['mean_attempts_to_first'], '20')
        self.assertEqual(rows['protected']['p_miss_after_n'], '0')
        self.assertAlmostEqual(float(rows['one_before']['p_miss_after_n']), .95**19)
        self.assertAlmostEqual(float(rows['protected']['mean_attempts_to_first']), sum(.95**i for i in range(20)))
        self.assertEqual(rows['no_drop']['mean_attempts_to_first'], 'infinite')

    def test_impossible_and_certain_cases(self):
        for cells, prob, mean in [('0,0,','0','infinite'), ('0,9,10','0','10'), ('0,10,10','1','10'),
                                  ('1,0,','0','1'), ('1,1,','1','1'), ('.1,0,1','0','1')]:
            r = single('loot', 't,'+cells)
            self.assertEqual((r['p_first_by_n'], r['mean_attempts_to_first']), (prob, mean))

    def test_extreme_tail_is_nonzero_and_compact(self):
        r = single('loot', 'tail,0.999999999999,10000000,')
        self.assertEqual(D(r['p_miss_after_n']), D('1e-120000000'))
        self.assertLess(len(r['p_miss_after_n']), 80)

    def test_invalid_headers_and_rows(self):
        for raw in ('', 'id,chance,attempts,guarantee_on\n','id,chance,attempts,attempts\na,0.1,2,3',
                    'id,chance,attempts,guarantee_on\na,1,2', 'id,chance,attempts,guarantee_on\na,1,2,,3'):
            with self.assertRaises(ValueError):
                balance.calculate('loot', io.StringIO(raw))

    def test_invalid_ranges_and_ids(self):
        cases = {'combat': ['b,0,2,0,0,1','a,1,2,-1,0,1','a,1,2,1,0,0','a,1,0,1,0,1'],
                 'economy': ['a,4,1,0,1,0,3','a,1,1,0,1,4,3','a,-1,0,0,0,0,'],
                 'loot': ['a,0.5,-1,', 'a,1.01,0,', 'a,20%,3,', 'a,1,3.1,', 'a,1,3,0',
                          'a,NaN,3,', 'a,1,10000001,', 'a,0,1,10000001','a,0,1,2.5',
                          'a,1_0,3,','a,0.5,1e13,', 'a,1e-13,1,', 'a,0.1,2,\na,0.2,2,',
                          ',0.5,2,', ' =1,0.5,1,', '@foo,0,2,', '-b,0.1,1,', '+foo,0.1,1,']}
        for mode, rows in cases.items():
            for row in rows:
                with self.subTest(mode=mode, row=row), self.assertRaises(ValueError):
                    single(mode, row)

    def test_output_never_overwrites_and_rejects_partial_results(self):
        with tempfile.TemporaryDirectory() as directory:
            here = Path(directory)
            entries, result = here/'in.csv', here/'out.csv'
            entries.write_text('id,chance,attempts,guarantee_on\nt,0.5,1,\n', encoding='utf-8-sig')
            cli(balance, 'loot', entries, '-o', result)
            previous = result.read_bytes()
            self.assertIn(b't,0.5,1,,0.5,0.5,2', previous)
            cli(balance, 'loot', entries, '-o', result, error=True)
            self.assertEqual(previous, result.read_bytes())
            entries.write_bytes(entries.read_bytes()+b'bad,2,0,\n')
            cli(balance, 'loot', entries, '-o', here/'bad.csv', error=True)
            self.assertFalse((here/'bad.csv').exists())


class LevelFlow(unittest.TestCase):
    def trace(self, rows, *, end='2026-01-03T00:00:00Z', hours=24, lag=0):
        body = 'event_id,unit,arm,event,utc\n' + '\n'.join(rows)
        return flow.analyze(io.StringIO(body), flow.utc(end), hours, lag)

    enter = 'e1,a,A,enter,2026-01-01T00:00:00Z'
    start = 'e2,a,A,start,2026-01-01T00:00:01Z'
    end = 'e3,a,A,clear,2026-01-01T00:00:03Z'

    def test_example_eligible_denominators(self):
        r = json.loads(cli(flow, EX/'level-flow.csv', '--as-of', '2026-01-03T00:00:00Z'))
        self.assertEqual(r['duplicate_events_ignored'], 1)
        a, b = r['arms']['A'], r['arms']['B']
        self.assertEqual((a['attempts'], a['retry_per_first_failure'], a['cleared_after_first_fail']), (3,1,1))
        self.assertEqual((b['pending'], b['crashed'], b['clear_without_cue']), (1,1,1))
        self.assertIsNone(b['retry_per_first_failure'])
        self.assertEqual([g['completion_per_mature_entry'] for g in [a,b]], [.5,.5])
        self.assertNotIn('P1', json.dumps(r))

    def test_boundary_is_half_open(self):
        for time, cleared in [('01T23:59:59.999999Z', 1), ('02T00:00:00Z', 0)]:
            r = self.trace([self.enter, self.start, 'e3,a,A,clear,2026-01-'+time])['arms']['A']
            self.assertEqual(r['cleared'], cleared)
            self.assertEqual(r['first_unresolved'], 1-cleared)

    def test_lag_and_snapshot(self):
        for lag, pending in [(0,0), (1,1)]:
            a = self.trace([self.enter], end='2026-01-02T00:00:00Z',lag=lag)['arms']['A']
            self.assertEqual(a['pending'],pending)
            self.assertEqual(a['no_start'],1-pending)
            self.assertIsNone(a['first_clear_per_starter'])
            self.assertEqual(a['completion_per_mature_entry'], None if pending else 0)
        self.assertEqual(self.trace([self.enter],end='2025-12-31T23:59:00Z')['entries_after_snapshot'],1)

    def test_reordered_rows_duplicate_and_stopped_on_first_clear(self):
        r = self.trace([self.end,self.enter,self.start,self.start,'e4,a,A,start,2026-01-01T00:00:07Z'])
        self.assertEqual((r['arms']['A']['first_clear'],r['arms']['A']['attempts']), (1,1))
        self.assertEqual(r['duplicate_events_ignored'],1)

    def test_same_time_uses_row_order(self):
        start = self.start.replace('01Z','00Z')
        end = self.end.replace('03Z','00Z')
        self.assertEqual(self.trace([self.enter,start,end])['arms']['A']['cleared'],1)
        with self.assertRaises(ValueError):
            self.trace([self.enter,end,start])

    def test_incomplete_attempt_is_not_a_defeat(self):
        a = self.trace([self.enter,self.start,'e4,a,A,start,2026-01-01T00:00:02Z',self.end])['arms']['A']
        self.assertEqual((a['first_fail'],a['first_unresolved'],a['incomplete_attempts'],a['cleared']), (0,1,1,1))
        self.assertIsNone(a['retry_per_first_failure'])

    def test_inconsistent_logs_fail_closed(self):
        for rows in ([],[self.start],[self.enter,self.end],[self.enter,self.start.replace(',A,',',B,')],
                     [self.enter,self.start.replace('e2','e1')],[self.enter,self.enter.replace('e1','e4')],
                     [self.enter,self.start.replace('start','open')],[self.enter.replace(',a,',',x@example.net,')],
                     [self.enter.replace('2026-01-01','2026-02-30')],[self.enter.replace('Z','')],
                     [self.enter,self.start,self.end.replace('clear','fail'),'e4,a,A,exit,2026-01-01T00:00:04Z']):
            with self.subTest(rows=rows), self.assertRaises(ValueError):
                self.trace(rows)

    def test_invalid_window(self):
        for hours,lag in ((0,0), (87601,0), (24,-1), (1,87601)):
            with self.assertRaises(ValueError):
                self.trace([self.enter],hours=hours,lag=lag)
