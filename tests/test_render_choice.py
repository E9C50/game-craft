"""Check matched comparisons, separate clocks, explicit review gaps and interactions."""
import copy
import json
import unittest

from test_tools import SK, load

comparison = load('render_compare', 'art')
SOURCE = SK/'game-art'/'examples'/'reflection.json'


class RenderComparison(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(SOURCE.read_text('utf8'))
        self.base, self.cheap, self.fog, self.both = self.data['variants']

    def run_comparison(self):
        return comparison.compare(self.data)

    def test_synthetic_station_decision(self):
        result = self.run_comparison()
        self.assertEqual(result['eligible'], ['local_reflection'])
        self.assertEqual(result['nondominated_on_observed_costs'], result['eligible'])
        v = result['variants']
        self.assertEqual(v['captures']['windows']['cold']['missed_cues'], ['reflected_sign'])
        self.assertEqual(v['combined']['windows']['cold']['failed'], ['over_count', 'gpu_headroom'])
        self.assertAlmostEqual(v['local_reflection']['windows']['warm']['mean_gpu_delta_ms'], 1.2)
        self.assertAlmostEqual(v['volume']['windows']['warm']['mean_gpu_delta_ms'], 1.9)
        self.assertAlmostEqual(v['combined']['windows']['warm']['mean_gpu_delta_ms'], 3.9)
        self.assertAlmostEqual(result['gpu_p95_limit_ms'], 1000/60-1)
        self.assertEqual(v['local_reflection']['observed_costs']['worst_gpu_p95_ms'], 15.2)
        for p in result['paired_feature_effects']:
            self.assertEqual(p['features'], ['fog', 'reflection'])
            self.assertAlmostEqual(p['first_after_second_ms'], 2.7)
            self.assertAlmostEqual(p['second_after_first_ms'], 2.0)
            self.assertAlmostEqual(p['interaction_ms'], .8)

    def test_order_independent_key_matching(self):
        self.cheap['runs'].reverse()
        self.data['variants'].reverse()
        result = self.run_comparison()
        self.assertEqual(result['baseline'], 'captures')
        self.assertEqual(result['eligible'], ['local_reflection'])

    def test_incomplete_cue_is_not_eligible(self):
        self.cheap['runs'][0]['cues']['actor_visible'] = None
        result = self.run_comparison()
        self.assertEqual(result['eligible'], [])
        self.assertEqual(result['variants']['local_reflection']['status'], 'unverified')

    def test_missing_cold_run_is_not_a_win(self):
        self.cheap['runs'].pop()
        result = self.run_comparison()
        self.assertEqual(result['variants']['local_reflection']['missing_windows'], ['cold'])
        self.assertEqual(result['eligible'], [])
        self.assertEqual(len(result['paired_feature_effects']), 1)

    def test_pair_effect_requires_all_four(self):
        self.data['variants'].remove(self.fog)
        self.assertFalse(self.run_comparison()['paired_feature_effects'])

    def test_overlapping_cpu_is_not_an_additional_display_interval(self):
        for f in self.cheap['runs'][0]['frames']:
            f['cpu_ms'] = 13.5
        d = self.run_comparison()
        self.assertEqual(d['eligible'], ['local_reflection'])
        self.assertEqual(d['variants']['local_reflection']['windows']['warm']['mean_display_ms'], 16)

    def test_memory_ceiling_and_gpu_reserve(self):
        self.data['max_mib'] = 864
        self.assertTrue(self.run_comparison()['eligible'])
        self.data['max_mib'] -= .01
        self.assertFalse(self.run_comparison()['eligible'])
        self.data['max_mib'] = 1024
        self.data['gpu_reserve_ms'] = 2
        self.assertFalse(self.run_comparison()['eligible'])

    def test_tradeoff_survives_dominance_filter(self):
        for r in self.base['runs']:
            r['cues']['reflected_sign'] = True
        r = self.run_comparison()
        self.assertEqual(len(r['eligible']), 2)
        self.assertEqual(r['nondominated_on_observed_costs'], ['captures'])
        for item in self.base['runs']:
            item['peak_mib'] = 960
        self.assertEqual(len(self.run_comparison()['nondominated_on_observed_costs']), 2)

    def test_fails_when_context_or_event_order_changes(self):
        run = self.cheap['runs'][0]
        run['context'] += ' different exposure'
        with self.assertRaisesRegex(ValueError, 'context changed'):
            self.run_comparison()
        run['context'] = self.base['runs'][0]['context']
        run['frames'][0]['event'] = 'different event'
        with self.assertRaisesRegex(ValueError, 'events'):
            self.run_comparison()

    def test_absent_gpu_missing_baseline_unknown_cues(self):
        for change in [
                lambda doc: doc['variants'].pop(0),
                lambda doc: doc['variants'][0]['runs'].pop(),
                lambda doc: doc['variants'][0]['runs'][0]['cues'].pop('actor_visible'),
                lambda doc: doc['variants'][0]['runs'][0]['cues'].update(actor_visible=0),
                lambda doc: doc['variants'][1].update(features=[]),
                lambda doc: doc['variants'][1]['runs'][0]['frames'][0].pop('gpu_ms'),
                lambda doc: doc.update(gpu_reserve_ms=20),
                lambda doc: doc.update(allowed_over=5),
                lambda doc: doc.update(max_interval_ms=10)]:
            sample = copy.deepcopy(self.data)
            change(sample)
            with self.assertRaises(ValueError):
                comparison.compare(sample)
