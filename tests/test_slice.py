"""Behavioral checks for the three offline slice tools, including deliberately broken fixtures."""
import itertools
import json
import subprocess
import sys
import tempfile
from pathlib import Path
import unittest

from test_tools import SK, load

route = load('route_audit', 'design')
motion = load('motion_audit', 'art')
returns = load('demo_return', 'business')


def example(skill, name):
    return json.loads((SK / ('game-' + skill) / 'examples' / (name+'.json')).read_text('utf-8'))


class Routes(unittest.TestCase):
    def setUp(self):
        self.map = example('design', 'canal')

    def audit(self):
        return route.analyze(self.map)

    def test_walk_gains_and_revisits(self):
        report = self.audit()
        self.assertTrue(report['ok'])
        self.assertEqual(report['states'], 10)
        self.assertEqual(report['shortest_walk'], report['walk_without_side_rooms'])
        steps = report['shortest_walk']
        self.assertEqual([x['room'] for x in steps], 'quay pump quay lock loft lock beacon'.split())
        self.assertEqual([x['gain'] for x in steps if 'gain' in x], [['grip'], ['wind']])

    def test_key_locked_behind_itself(self):
        self.map['edges'][0]['needs'] = ['grip']
        r = self.audit()
        self.assertFalse(r['ok'])
        self.assertIsNone(r['shortest_walk'])
        self.assertEqual(r['cannot_finish']['states'], 1)
        self.assertEqual(len(r['unreachable_on_foot']), 5)

    def test_starting_grant(self):
        self.map['edges'][0]['needs'] = ['grip']
        self.map['initial'] = ['grip']
        self.assertTrue(self.audit()['ok'])
        self.assertEqual(len(self.audit()['shortest_walk']), 5)

    def test_reload_only_exit(self):
        self.map['edges'][5]['both'] = False
        r = self.audit()
        self.assertFalse(r['ok'])
        self.assertEqual(r['cannot_finish']['states'], 0)
        self.assertEqual(r['requires_reload']['states'], 1)
        self.assertEqual(r['requires_reload']['path'][-1]['room'], 'cove')
        self.assertEqual(r['requires_reload']['checkpoint'], 'quay')

    def test_permanent_trap_on_entering_checkpoint(self):
        self.map['edges'][5]['both'] = False
        self.map['checkpoints'].append('cove')
        r = self.audit()
        self.assertFalse(r['ok'])
        self.assertEqual(r['requires_reload']['states'], 0)
        self.assertEqual(r['cannot_finish']['checkpoint'], 'cove')
        self.assertEqual(r['cannot_finish']['flags'], ['grip', 'wind'])

    def test_required_boss_bypass(self):
        self.map['edges'].append({'from':'quay', 'to':'beacon'})
        r = self.audit()
        self.assertFalse(r['ok'])
        self.assertEqual(r['missing_required_at_goal']['flags'], [])
        self.assertEqual(len(r['missing_required_at_goal']['path']), 2)

    def test_side_branch_is_actually_required(self):
        self.map['side_rooms'] = ['loft']
        r = self.audit()
        self.assertFalse(r['ok'])
        self.assertIsNone(r['walk_without_side_rooms'])
        self.assertTrue(r['shortest_walk'])

    def test_inaccessible_decoration(self):
        self.map['rooms'].append('unwired')
        self.assertEqual(self.audit()['unreachable_on_foot'], ['unwired'])
        self.assertFalse(self.audit()['ok'])

    def test_reload_can_introduce_a_new_missed_boss(self):
        self.map = {'rooms':['entry','jump','boss','exit'], 'start':'entry', 'goal':'exit',
                    'must_have':['won'], 'edges':[
                        {'from':'entry','to':'jump','gives':['hook']},
                        {'from':'jump','to':'boss','gives':['won']},
                        {'from':'boss','to':'exit'},
                        {'from':'entry','to':'exit','needs':['hook']}]}
        r = self.audit()
        self.assertEqual(r['missing_required_at_goal']['states'], 1)
        self.assertIn('reload',[s['via'] for s in r['missing_required_at_goal']['path']])
        self.assertFalse(r['ok'])

    def test_room_is_safe_only_with_right_inventory(self):
        self.map = {'rooms':['a','b','c'], 'start':'a', 'goal':'c', 'edges':[
            {'from':'a','to':'b','gives':['key']}, {'from':'a','to':'b'},
            {'from':'b','to':'c','needs':['key']}]}
        r = self.audit()
        self.assertEqual(r['requires_reload']['flags'], [])
        self.assertEqual(r['requires_reload']['states'], 1)
        self.assertFalse(r['ok'])

    def test_exhaustive_small_graphs_against_simple_walks(self):
        # In a four-room graph with no flags, a shortest successful walk is simple.
        rooms = list('abcd')
        pairs = [(x,y) for x in 'abc' for y in rooms if x != y]
        for bits in range(1, 2**len(pairs)):
            edges = [p for i,p in enumerate(pairs) if bits & (1 << i)]
            def reaches(a,b):
                paths = [(a,) + via + (b,) for k in range(3)
                         for via in itertools.permutations(set(rooms)-{a,b}, k)]
                return a == b or any(all(step in edges for step in zip(path,path[1:])) for path in paths)
            expected = all(reaches('a',v) and reaches(v,'d') for v in rooms)
            data = {'rooms': rooms, 'start':'a', 'goal':'d',
                    'edges':[{'from':a,'to':b} for a,b in edges]}
            self.assertEqual(route.analyze(data)['ok'], expected, edges)

    def test_bad_flags_states_and_edges(self):
        for key, value in [('rooms',['x','x']),('start','missing'),('extra',[]),('initial',1),
                           ('must_have',['unknown']),('checkpoints',['beacon']),('side_rooms',['quay']),
                           ('edges',[]),('edges',self.map['edges']*2)]:
            with self.subTest(key=key,value=value), self.assertRaises(ValueError):
                route.analyze({**self.map, key:value})
        for bad in [{'both':1},{'both':True},{'from':'beacon'},{'need':[]},{'needs':'wind'}]:
            data = example('design','canal')
            data['edges'][0].update(bad)
            with self.subTest(bad=bad), self.assertRaises(ValueError):
                route.analyze(data)

    def test_explicit_limit_never_returns_partial_success(self):
        with self.assertRaisesRegex(ValueError,'limit'):
            route.analyze(self.map, limit=9)
        self.assertTrue(route.analyze(self.map, limit=10)['ok'])


class Motion(unittest.TestCase):
    def setUp(self):
        self.sheet = example('art','exchange')
        self.tap = self.sheet['moves'][0]
        self.counter = self.sheet['counters'][0]

    def result(self):
        return motion.analyze(self.sheet)

    def test_sample_press_and_shared_pause(self):
        r = self.result()
        self.assertTrue(r['ok'])
        self.assertEqual(r['moves'][0]['active_half_open'], [5,8])
        self.assertAlmostEqual(r['moves'][0]['one_hit_ms'], 1000*19/60, places=3)
        self.assertAlmostEqual(r['moves'][0]['whiff_ms'], 1000*17/60, places=3)
        c = r['counters'][0]
        self.assertEqual(c['press_inclusive'], [16,21])
        self.assertEqual(c['cue_to_last_ms'], 300)
        self.assertEqual(c['punish_margin_ticks'], 3)

    def test_equal_total_wrong_contact(self):
        self.tap['poses'][0][1] -= 1
        self.tap['poses'][-1][1] += 1
        r = self.result()
        self.assertFalse(r['ok'])
        self.assertTrue(any('touch' in error for error in r['moves'][0]['errors']))

    def test_short_pose_sheet(self):
        self.tap['poses'].pop()
        self.assertIn('duration',self.result()['moves'][0]['errors'][0])

    def test_split_contact_and_zero_startup(self):
        self.tap.update(startup=0, recovery=0, poses=[['one',1,True],['two',2,True]])
        self.assertTrue(self.result()['ok'])

    def test_tie_and_late_reply(self):
        for stun, margin in [(8,-1),(9,0),(10,1)]:
            self.counter['stun'] = stun
            r = self.result()
            self.assertEqual(r['ok'], margin>0)
            self.assertEqual(r['counters'][0]['punish_margin_ticks'],margin)

    def test_late_cue_and_travel(self):
        self.counter['cue'] = 22
        self.assertIsNone(self.result()['counters'][0]['press_inclusive'])
        self.assertFalse(self.result()['ok'])
        self.counter['travel'] = 1
        self.assertEqual(self.result()['counters'][0]['press_inclusive'], [22,22])

    def test_windows_against_tick_enumeration(self):
        for cue, delay, length, lag in itertools.product([0,19,23,25], range(4), range(1,9), range(4)):
            self.counter.update(cue=cue, guard_delay=delay, guard_ticks=length, latency=lag)
            presses = [p for p in range(cue,25) if 24 in range(p+lag+delay, p+lag+delay+length)]
            r = self.result()['counters'][0]
            self.assertEqual(r['press_count'], len(presses))
            self.assertEqual(r['press_inclusive'], [presses[0],presses[-1]] if presses else None)

    def test_invalid_move_identifiers_numbers_and_poses(self):
        for field, value in [('id','sweep'),('id',''),('active',0),('startup',True),('recovery',-1),
                             ('hitstop',2.5),('poses',[]),('poses',[['x',5,1]]),('poses',[['x',0,False]])]:
            data = example('art','exchange')
            data['moves'][0][field] = value
            with self.subTest(field=field,value=value), self.assertRaises(ValueError):
                motion.analyze(data)

    def test_unknown_move_and_empty_guard(self):
        for change in [{'reply':'missing'},{'cue':-1},{'guard_ticks':0},{'latency':False},{'junk':0}]:
            self.sheet['counters'] = [{**self.counter, **change}]
            with self.assertRaises(ValueError):
                self.result()

    def test_independent_pose_check(self):
        self.sheet['counters'] = []
        self.assertTrue(self.result()['ok'])
        self.tap['poses'][2][2] = False
        self.assertFalse(self.result()['ok'])


class Observation(unittest.TestCase):
    def setUp(self):
        self.records = example('business','observations')

    def test_sample_windows(self):
        r = returns.summarize(self.records)
        self.assertEqual(r['observed_units_by_event']['rematch'],2)
        for key, expected in [('finish',(2,4,1,0)),('crash',(1,4,1,0)),
                              ('free_use',(2,4,0,1)),('rematch',(1,2,1,2))]:
            result = r['windows'][key]
            self.assertEqual(tuple(result[x] for x in ('yes','eligible','pending','not_exposed')),expected)
            self.assertEqual(result['fraction'],expected[0]/expected[1])

    def test_zero_denominator_and_crash(self):
        r = returns.summarize(self.records[-1:])['windows']
        self.assertIsNone(r['free_use']['fraction'])
        self.assertIsNone(r['rematch']['fraction'])
        self.assertEqual(r['crash']['fraction'],1)

    def test_early_success_stays_pending(self):
        r = returns.summarize([self.records[3]])['windows']
        self.assertEqual(r['rematch']['pending'],1)
        self.assertEqual(r['rematch']['yes'],0)
        self.assertEqual(r['free_use']['yes'],1)

    def test_endpoints(self):
        r = returns.summarize([self.records[0]],finish=240,transfer=78,replay=31)
        for name in ('finish','free_use','rematch'):
            self.assertEqual(r['windows'][name]['fraction'],0)
        r = returns.summarize([self.records[0]],finish=241,transfer=79,replay=32)
        for name in ('finish','free_use','rematch'):
            self.assertEqual(r['windows'][name]['fraction'],1)

    def test_failed_retries_never_count_as_rematches(self):
        r = returns.summarize(self.records[1:3])
        self.assertEqual(r['observed_units_by_event']['retry'],2)
        self.assertEqual(r['windows']['free_use']['yes'],0)
        self.assertEqual(r['windows']['rematch']['yes'],0)

    def test_missing_choice(self):
        row = {'unit':'a','seconds':1000,'events':[[0,'enter'],[10,'finish'],[10,'leave']]}
        r = returns.summarize([row])
        self.assertEqual(r['finished_without_choice_observed'],1)
        self.assertEqual(r['windows']['rematch']['not_exposed'],1)

    def test_same_second_respects_order(self):
        row = {'unit':'a','seconds':900,'events':[[0,'enter'],[5,'unlock'],[5,'free_use']]}
        self.assertEqual(returns.summarize([row])['windows']['free_use']['yes'],1)
        row['events'][1:] = row['events'][:0:-1]
        with self.assertRaises(ValueError):
            returns.summarize([row])

    def test_bad_observations(self):
        for events in [[], [[1,'enter']], [[0,'enter'],[1,'unknown']], [[0,'enter'],[1,'unlock'],[2,'unlock']],
                       [[0,'enter'],[2,'retry'],[1,'finish']], [[0,'enter'],[4,'rematch']],
                       [[0,'enter'],[1,'leave'],[2,'retry']], [[0,'enter'],[7,'choice']],
                       [[0,'enter'],[False,'unlock']], [[0,'enter'],[1,'finish'],[2,'free_use']],
                       [[0,'enter'],[1001,'finish']], [[0,'enter'],[2,'crash'],[3,'retry']]]:
            with self.subTest(events=events), self.assertRaises(ValueError):
                returns.summarize([{'unit':'a','seconds':1000,'events':events}])

    def test_bad_unit_and_horizon(self):
        for rows in [[], self.records*2, [dict(self.records[0],unit='')], [dict(self.records[0],name='x')]]:
            with self.assertRaises(ValueError):
                returns.summarize(rows)
        with self.assertRaises(ValueError):
            returns.summarize(self.records,replay=0)


class CommandLine(unittest.TestCase):
    def run_case(self, module, text, code):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'local sample.json'
            path.write_text(text, encoding='utf-8-sig')
            proc = subprocess.run([sys.executable, '-I','-B','-S','-X','utf8',module.__file__,str(path)],
                                  capture_output=True, text=True, encoding='utf-8', timeout=15, cwd=tmp)
            self.assertEqual(proc.returncode,code,proc.stderr)
            self.assertNotIn('Traceback',proc.stderr)
            if code != 2:
                self.assertFalse(json.loads(proc.stdout)['ok'])
            else:
                self.assertIn('duplicate', proc.stderr.replace('repeated','duplicate'))
                self.assertFalse(proc.stdout)

    def test_duplicate_fields_fail_before_work(self):
        for module in [route, motion, returns]:
            self.run_case(module,'{"x":1,"x":2}',2)

    def test_failed_audits_return_report_and_nonzero(self):
        data = example('design','canal')
        data['edges'][5]['both'] = False
        self.run_case(route,json.dumps(data),1)
        data = example('art','exchange')
        data['counters'][0]['cue'] = 50
        self.run_case(motion,json.dumps(data),1)
