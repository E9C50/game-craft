"""Check distinct units, exact return days, receipt ordering, maturity and exclusions."""
import csv
from datetime import timedelta
import io
import json
import random
import unittest

from test_tools import SK, load

cohort = load('cohort_audit', 'business')
SOURCE = SK / 'game-business' / 'examples' / 'returns.csv'
STAMP = cohort.utc('2026-01-10T12:00:00Z')
ORIGIN = cohort.utc('2026-01-01T23:59:00Z')
HOUR = timedelta(hours=1)


def at(hours):
    return (ORIGIN + HOUR*hours).isoformat().replace('+00:00', 'Z')


def report(rows, snapshot=STAMP, **kw):
    f = io.StringIO()
    csv.writer(f).writerows([cohort.COLUMNS, *rows])
    f.seek(0)
    return cohort.analyze(f, snapshot, **kw)


def event(key, kind='enter', h=0, sid='s1', delay=0, group='A', unit='u'):
    return [key, unit, group, sid, kind, at(h), at(h+delay)]


class ReturnWindows(unittest.TestCase):
    def setUp(self):
        with SOURCE.open(encoding='utf8', newline='') as f:
            self.rows = list(csv.reader(f))[1:]

    def test_example(self):
        data = report(self.rows, lag_hours=2)
        self.assertEqual((data['units'], data['duplicate_events_ignored'], data['receipts_after_snapshot']), (8, 1, 1))
        a, b = (data['arms'][k] for k in 'AB')
        for day in [*a.values(), *b.values()]:
            self.assertEqual((day['mature'], day['pending'], day['entered']), (3, 1, 4))
        self.assertEqual(a['D1']['opened_rate'], b['D1']['opened_rate'])
        self.assertEqual((a['D1']['opened_sessions'], a['D1']['playing_sessions']), (3, 2))
        self.assertEqual((a['D1']['played_rate'], b['D1']['played_rate']), (1/3, 2/3))
        self.assertEqual((a['D1']['claim_without_play'], a['D1']['opted_out']), (1, 1))
        self.assertEqual((a['D7']['played'], b['D7']['played']), (1, 0))
        self.assertEqual((b['D7']['crashed'], b['D7']['retry_without_play']), (1, 1))

    def test_late_correction_is_not_future_leakage(self):
        now = report(self.rows, STAMP + 2*HOUR, lag_hours=2)
        self.assertEqual(now['arms']['B']['D7']['played'], 1)
        self.assertEqual((now['arrivals_beyond_lag'], now['receipts_after_snapshot']), (1, 0))
        self.assertEqual(report(self.rows, STAMP)['arms']['B']['D7']['played'], 0)

    def test_permutation_invariance(self):
        baseline = report(self.rows, lag_hours=2)
        rng = random.Random(1254)
        for i in range(20):
            rng.shuffle(self.rows)
            self.assertEqual(report(self.rows, lag_hours=2), baseline)

    def test_start_inclusive_end_exclusive(self):
        rows = [event('a'), event('b', 'open', 24, 'b'), event('c', 'play', 24, 'b'),
                event('d', 'open', 48, 'd'), event('e', 'play', 48, 'd')]
        arm = report(rows, days=[1, 2, 7])['arms']['A']
        self.assertEqual([row['playing_sessions'] for row in arm.values()], [1, 1, 0])

    def test_equal_end_matures(self):
        rows = [event('a'), event('b', 'open', 24, 'b')]
        for delta in [-1, 0, 1]:
            start = ORIGIN + 50*HOUR + timedelta(microseconds=delta)
            day = report(rows, start, lag_hours=2)['arms']['A']['D1']
            self.assertEqual(day['mature'], int(delta >= 0))
            self.assertEqual(day['played_rate'], 0 if delta >= 0 else None)
            self.assertEqual(day['opened'], int(delta >= 0))

    def test_midnight_first_session_never_counts(self):
        rows = [event('a'), event('b', 'play', .25), event('c', 'crash', .3)]
        r = report(rows, clock='utc')['arms']['A']['D1']
        self.assertEqual((r['played'], r['play_from_earlier_session'], r['crashed']), (0, 1, 1))
        self.assertIsNone(r['played_per_opened'])
        rows += [event('d', 'open', .5, 'd'), event('e', 'play', .6, 'd')]
        self.assertEqual(report(rows, clock='utc')['arms']['A']['D1']['played'], 1)
        self.assertEqual(report(rows)['arms']['A']['D1']['played'], 0)

    def test_other_session_crosses_start(self):
        rows = [event('a'), event('b', 'open', 20, 'b'), event('c', 'play', 26, 'b'),
                event('d', 'open', 27, 'd'), event('e', 'claim', 28, 'd')]
        day = report(rows)['arms']['A']['D1']
        self.assertEqual((day['opened'], day['played'], day['claim_without_play']), (1, 0, 1))

    def test_retry_and_claim_flags_overlap(self):
        rows = [event('a'), event('b', 'open', 27, 'b'), event('c', 'retry', 28, 'b'),
                event('d', 'claim', 29, 'b')]
        r = report(rows)['arms']['A']['D1']
        self.assertEqual((r['retry_without_play'], r['claim_without_play'], r['opened_without_play']), (1, 1, 1))
        rows.append(event('e', 'play', 30, 'b'))
        r = report(rows)['arms']['A']['D1']
        self.assertEqual((r['retry_without_play'], r['claim_without_play'], r['played']), (0, 0, 1))

    def test_pending_excluded_even_with_early_play(self):
        rows = [event('a'), event('b', 'open', 25, 'b'), event('c', 'play', 26, 'b')]
        day = report(rows, ORIGIN+28*HOUR)['arms']['A']['D1']
        self.assertEqual((day['played'], day['pending'], day['played_rate']), (0, 1, None))

    def test_earliest_receipt_and_no_ids(self):
        rows = [event('a', delay=3, unit='private-name'), event('a', delay=1, unit='private-name')]
        data = report(rows, lag_hours=2)
        self.assertEqual(data['arrivals_beyond_lag'], 0)
        self.assertNotIn('private-name', json.dumps(data))

    def test_invalid_and_partial_histories(self):
        for e in [event('b'), event('a', 'play'), event('b', 'play', 1, 'other'),
                  event('b', 'open', 3), event('b', 'play', -1), event('b', 'retry', group='B'),
                  event('b', 'other'), event('b', 'crash', delay=-1), event('=a', 'play')]:
            with self.subTest(e=e), self.assertRaises(ValueError):
                report([event('a'), e])
        for rows in [[], [event('a', 'open')], [event('a', h=1000)], [event('a')[:-1]]]:
            with self.assertRaises(ValueError):
                report(rows)

    def test_duplicate_id_different_payload_fails(self):
        with self.assertRaisesRegex(ValueError, 'conflicting duplicate'):
            report([event('a'), event('a', unit='second')])

    def test_bad_options(self):
        for args in [dict(clock='local'), dict(days=[0]), dict(days=[1, 1]), dict(days=[]),
                     dict(days=[False]), dict(days=[3651]), dict(lag_hours=-1)]:
            with self.subTest(args=args), self.assertRaises(ValueError):
                report(self.rows, **args)

    def test_rejects_local_timestamp_or_ambiguous_header(self):
        for stamp in ['2026-01-01', '2026-03-01T00:00:00', '2026-02-30T00:00:00Z']:
            with self.assertRaises(ValueError):
                cohort.utc(stamp)
        with self.assertRaises(ValueError):
            cohort.analyze(io.StringIO('unit,arm,utc,utc'), STAMP)
