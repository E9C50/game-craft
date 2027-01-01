"""Independent shot arithmetic, bad data and command-line exit status."""
import copy
import json
import math
from pathlib import Path
import random
import subprocess
import sys
import tempfile
import unittest

from test_tools import SK, load

shot = load('shot_audit', 'art')
example = SK / 'game-art' / 'examples' / 'shot.json'


class Shot(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(example.read_text(encoding='utf8'))
        self.run = self.data['runs'][0]
        self.left = self.data['gaze'][0]
        self.point = self.left['samples'][0]

    def report(self):
        return shot.audit(self.data)

    def test_input(self):
        report = self.report()
        self.assertEqual(report['failed_checks'], 0)
        self.assertAlmostEqual(report['closure']['left lid midline']['peak_mm'], .3)
        self.assertAlmostEqual(report['gaze']['left to lamp']['peak_deg'],
                               math.degrees(math.atan(.032)-math.atan(.03)))
        self.assertEqual(report['events']['brake commits']['signed_error_ms'], -2)
        run = report['runs']['warm display']
        self.assertAlmostEqual(run['fps_over_intervals'], 4000/66)
        self.assertEqual(run['first_over']['id'], 143)
        self.assertAlmostEqual(run['excess_ms'], 4/3)
        self.assertEqual(run['separate_timings']['cpu_ms']['p95_ms'], 11)

    def test_twenty_intervals(self):
        self.run['frames'] = [dict(id=i, interval_ms=45 if i == 7 else 16,
                                   event='lever' if i == 7 else 'other') for i in range(20)]
        result = shot.profile(self.run)
        self.assertEqual(result['mean_ms'], 17.45)
        self.assertEqual(result['p95_ms'], 16)
        self.assertEqual(result['p99_ms'], 45)
        self.assertEqual(result['total_ms'], 349)
        self.assertEqual(round(result['fps_over_intervals'], 2), 57.31)
        self.assertEqual(result['worst']['event'], 'lever')
        self.assertEqual(result['failed'], ['peak'])
        self.assertEqual(result['longest_over'], 1)

    def test_bursts_and_independent_runs(self):
        bad = copy.deepcopy(self.run)
        bad['name'] = 'cold'
        self.data['runs'].append(bad)
        for i, t in enumerate([18, 16, 18, 18]):
            bad['frames'][i]['interval_ms'] = t
        out = self.report()['runs']
        self.assertEqual(out['cold']['failed'], ['over_count'])
        self.assertEqual(out['cold']['longest_over'], 2)
        self.assertEqual(out['cold']['worst']['id'], 141)
        self.assertFalse(out['warm display']['failed'])

    def test_exact_budget(self):
        self.run.update(target_fps=50, allowed_over=0)
        self.run['frames'][2]['interval_ms'] = 20
        self.assertIsNone(shot.profile(self.run)['first_over'])

    def test_known_angles(self):
        self.point.update(origin_mm=[0, 0, 0], target_mm=[0, 0, 7])
        for angle in (0, 1, 10, 45, 90, 135, 180):
            r = math.radians(angle)
            self.point.update(axis=[2*math.sin(r), 0, 2*math.cos(r)])
            self.assertAlmostEqual(shot.angle(self.point), angle)

    def test_random_rotations(self):
        gen = random.Random(36)
        for _ in range(100):
            a, b = [[gen.uniform(-10, 10) for _ in range(3)] for _ in range(2)]
            cosine = sum(x*y for x, y in zip(a, b))/(math.hypot(*a)*math.hypot(*b))
            self.point.update(origin_mm=[0, 0, 0], axis=a, target_mm=b)
            self.assertAlmostEqual(shot.angle(self.point), math.degrees(math.acos(cosine)))

    def test_sparse_window_and_missed_end(self):
        for key, value in [('max_step_ms', 19), ('start_ms', 1099), ('end_ms', 1121)]:
            track = dict(self.left, **{key: value})
            self.assertEqual(shot.probe(track, True)['failed'], ['coverage'])

    def test_failed_gaze_and_lip(self):
        self.left['limit_deg'] = .05
        self.data['closure'][1]['samples'][-1]['upper_mm'][0] = 1
        out = self.report()
        self.assertEqual(out['failed_checks'], 2)
        self.assertEqual(out['gaze']['left to lamp']['first_over_ms'], 1120)
        self.assertAlmostEqual(out['closure']['lip midline on B']['peak_mm'], math.sqrt(1.01))

    def test_event_cardinality(self):
        for observed, bad in [([], ['missing']), ([0, 1], ['duplicate']), ([2339], ['timing']),
                              ([2340], []), ([2380], []), ([2381], ['timing'])]:
            self.data['events'][0]['observed_ms'] = observed
            self.assertEqual(self.report()['events']['grip locks']['failed'], bad)

    def test_duplicate_timing_is_preserved_without_selecting_one_hit(self):
        commit = self.data['events'][1]
        for times, offsets in [([], []), ([2730, 2730], [30, 30]), ([2710, 2691], [10, -9])]:
            commit['observed_ms'] = times
            report = self.report()
            self.assertEqual(report['failed_checks'], 1)
            item = report['events']['brake commits']
            self.assertIsNone(item['signed_error_ms'])
            self.assertEqual(item['offsets_ms'], offsets)
            self.assertEqual(item['failed'], ['duplicate' if times else 'missing'])

    def test_invalid_arrays_names_times_vectors(self):
        for doc in [None, [], {}, {'shot': 'a'}, {'shot': 'x', 'gaze': []},
                    {'shot': 'x', 'gaze': [self.left]*2}, dict(self.data, extra=1)]:
            with self.assertRaises(ValueError):
                shot.audit(doc)
        for key, val in [('t_ms', 1120), ('axis', [0]*3), ('axis', [.1]),
                         ('target_mm', self.point['origin_mm']), ('axis', [1, True, 1]),
                         ('axis', [math.nan]*3), ('t_ms', math.inf)]:
            with self.assertRaises(ValueError):
                shot.probe(dict(self.left, samples=[dict(self.point, **{key: val}),
                                                    self.left['samples'][1]]), True)

    def test_incomplete_run_and_spurious_fields(self):
        for key, val in [('id', 155), ('id', -1), ('interval_ms', 0), ('cpu_ms', None),
                         ('event', ' '), ('other', 3)]:
            with self.assertRaises(ValueError):
                frames = copy.deepcopy(self.run['frames'])
                frames[1][key] = val
                shot.profile(dict(self.run, frames=frames))
        del self.run['frames'][0]['gpu_ms']
        with self.assertRaises(ValueError):
            self.report()

    def test_cli_codes(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d)/'report input.json'
            for payload, expected in [(json.dumps(self.data), 0),
                                      (json.dumps(dict(self.data, events=[
                                          dict(self.data['events'][0], observed_ms=[])])), 1),
                                      ('{"shot":"a","shot":"b"}', 2), ('[', 2),
                                      (json.dumps(self.data).replace('2365', 'NaN'), 2)]:
                p.write_text(payload, encoding='utf8')
                proc = subprocess.run([sys.executable, '-I', '-S', '-B', shot.__file__, str(p)],
                                      timeout=15, capture_output=True, encoding='utf8')
                self.assertEqual(proc.returncode, expected, proc.stderr)
                if expected != 2:
                    self.assertEqual(json.loads(proc.stdout)['failed_checks'], expected)
                else:
                    self.assertNotIn('Traceback', proc.stderr)

art = load('art_budget', 'art')


class LightTransport(unittest.TestCase):
    def test_tilt_and_fresnel(self):
        s = art.light(1000, .18, 60, 75, 1.5)
        self.assertAlmostEqual(s['surface_lux'], 500)
        self.assertAlmostEqual(s['lambert_cd_m2'], 90/math.pi)
        self.assertAlmostEqual(s['dielectric_F0'], .04)
        self.assertAlmostEqual(s['schlick_view_estimate'], .2547298840866144)
        self.assertEqual(art.light(1000, 1, 95, 0, 1.5)['surface_lux'], 0)
        self.assertAlmostEqual(art.light(100, 1, 0, 90, 1.333)['schlick_view_estimate'], 1)

    def test_atmospheric_example(self):
        s = art.air(30, .04, 10, 2, 3)
        self.assertAlmostEqual(s['transmittance'], .30119421191220214)
        self.assertAlmostEqual(s['signal_after'], 5.108359483385415)
        self.assertAlmostEqual(s['background_after'], 2.698805788087798)
        self.assertAlmostEqual(s['half_distance_m'], 17.328679513998633)
        half = art.air(30, math.log(2)/30, 2, 10, 3)
        self.assertAlmostEqual(half['absolute_difference_after'], 4)
        self.assertAlmostEqual(half['signal_after'], 2.5)

    def test_air_zero_and_dense(self):
        self.assertIsNone(art.air(40, 0, 20, 1, 5)['half_distance_m'])
        self.assertEqual(art.air(0, 10, 20, 1, 5)['signal_after'], 20)
        self.assertEqual(art.air(1e6, 10, 20, 1, 5)['signal_after'], 5)
        self.assertAlmostEqual(art.air(30, .04, 10, 2, 3)['transmittance'],
                               art.air(15, .04, 10, 2, 3)['transmittance']**2)

    def test_invalid_parameters(self):
        from test_tools import cli
        for args in [('air', '-5', '1'), ('air', '3', 'nan'), ('air', '1', '-1')]:
            cli(art, *args, '--signal', 1, '--background', 2, '--veiling', 1, error=True)
        for args in [('light', 100, 1.5), ('light', 1, .3, '--view', 95),
                     ('light', 'inf', .6), ('light', 1, .5, '--ior', .5)]:
            cli(art, *args, error=True)
