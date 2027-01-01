"""Verify scheduling witnesses against the actual calendars and precedence edges."""
from datetime import datetime, timedelta
import json
import random
import unittest

from test_tools import SK, load

plan = load('schedule', 'director')
SOURCE = SK/'game-director'/'examples'/'stations.json'


def stamp(hour):
    return '2026-04-03T%02d:%02d' % (int(hour), 30 if hour % 1 else 0)


def task(name, owner, low, high, after=(), **kwargs):
    return dict(id=name, owner=owner, hours=[low, high], after=list(after), **kwargs)


def example(tasks, targets, stop=13):
    return {'calendars': {'a': [[stamp(9), stamp(14), 1]], 'b': [[stamp(9), stamp(14), 1]]},
            'tasks': tasks, 'options': [{'id': 'demo', 'deadline': stamp(stop), 'deliver': targets}]}


class DeliverySchedule(unittest.TestCase):
    def setUp(self):
        self.data = json.loads(SOURCE.read_text('utf8'))

    def test_three_real_options(self):
        four, three, two = plan.analyze(self.data)['options'].values()
        self.assertEqual(four['optimistic']['unfinished_tasks'], ['check-4'])
        self.assertEqual(four['optimistic']['owners_below_required_hours'], [])
        self.assertEqual(four['optimistic']['owners']['code']['idle_hours'], 1)
        self.assertEqual(four['conservative']['owners']['art']['required_hours'], 36)
        self.assertEqual(four['conservative']['owners']['art']['unscheduled_hours'], 12)
        self.assertEqual(three['conservative']['owners']['art']['margin_before_dependencies'], -5)
        self.assertTrue(three['optimistic']['scheduled_by_deadline'])
        self.assertEqual(two['conservative']['finish'], '2026-01-12T12:00')
        for scenario in ['optimistic', 'conservative']:
            self.assertTrue(two[scenario]['scheduled_by_deadline'])
            for person in two[scenario]['owners'].values():
                self.assertEqual(person['available_hours'], 24)
                self.assertEqual(person['reserved_hours'], 6)
        self.assertEqual(len(two['omitted_tasks']), 6)

    def test_independent_schedule_verification(self):
        rng = random.Random(486)
        for i in range(60):
            tasks = []
            for j in range(8):
                deps = rng.sample([str(k) for k in range(j)], rng.randint(0, min(j, 2)))
                duration = rng.choice([.5, 1, 1.5])
                tasks.append(task(str(j), rng.choice('ab'), duration, duration+1, deps))
            data = example(tasks, [str(i) for i in range(8)])
            self.verify_witness(data)
        self.verify_witness(self.data)

    def verify_witness(self, data):
        step = timedelta(minutes=30)
        time = datetime.fromisoformat
        avail = {}
        for who, shifts in data['calendars'].items():
            avail[who] = set()
            for start, end, reserve in shifts:
                a = time(start)
                while a < time(end)-timedelta(hours=reserve):
                    avail[who].add(a)
                    a += step
        tasks = {t['id']: t for t in data['tasks']}
        for option in plan.analyze(data)['options'].values():
            for i, name in enumerate(['optimistic', 'conservative']):
                case = option[name]
                used, endings = {who: set() for who in avail}, {}
                for row in case['tasks']:
                    task_id, owner = row['task'], row['owner']
                    task_data = tasks[task_id]
                    self.assertEqual(owner, task_data['owner'])
                    used_hours = 0
                    for start, end in row['blocks']:
                        for p in task_data['after']:
                            self.assertIsNotNone(endings[p])
                            self.assertLessEqual(endings[p], start)
                        self.assertLessEqual(end, option['deadline'])
                        t = time(start)
                        while t < time(end):
                            self.assertIn(t, avail[owner])
                            self.assertNotIn(t, used[owner])
                            used[owner].add(t)
                            used_hours += .5
                            t += step
                    self.assertEqual(used_hours+row['unscheduled_hours'], task_data['hours'][i])
                    if not row['unscheduled_hours']:
                        self.assertEqual(row['finish'], row['blocks'][-1][1])
                    endings[task_id] = row['finish']
                self.assertEqual(case['scheduled_by_deadline'], all(endings.values()))
                for who, hours in case['owners'].items():
                    self.assertEqual(len(used[who])/2 + hours['idle_hours'], hours['available_hours'])
                    self.assertEqual(len(used[who])/2 + hours['unscheduled_hours'], hours['required_hours'])

    def test_reorder_can_unlock_a_solution(self):
        a = task('unrelated', 'a', 2, 2)
        b = task('source', 'a', 2, 2)
        c = task('consume', 'b', 2, 2, ['source'])
        def run(order):
            data = example(order, ['unrelated', 'consume'])
            return plan.analyze(data)['options']['demo']['optimistic']
        self.assertFalse(run([a, b, c])['scheduled_by_deadline'])
        self.assertEqual(run([b, a, c])['finish'], stamp(13))

    def test_time_release_backfills_a_gap(self):
        data = example([task('late', 'a', 1, 1, ready=stamp(12)),
                        task('other', 'a', 3, 3)], ['late', 'other'])
        result = plan.analyze(data)['options']['demo']['optimistic']
        self.assertTrue(result['scheduled_by_deadline'])
        self.assertEqual(result['tasks'][1]['blocks'], [[stamp(9), stamp(12)]])

    def test_blocked_parent_blocks_entire_child(self):
        data = example([task('x', 'a', 4.5, 5), task('y', 'b', 2, 3, ['x'])], ['y'])
        case = plan.analyze(data)['options']['demo']['optimistic']
        self.assertEqual(case['owners_below_required_hours'], ['a'])
        self.assertEqual(case['tasks'][1]['blocked_by'], ['x'])
        self.assertEqual(case['tasks'][1]['unscheduled_hours'], 2)
        self.assertEqual(case['owners']['b']['idle_hours'], 4)

    def test_deadline_clips_shift(self):
        data = example([task('x', 'a', 1.5, 2)], ['x'], 10.5)
        result = plan.analyze(data)['options']['demo']
        self.assertEqual(result['optimistic']['finish'], stamp(10.5))
        self.assertFalse(result['conservative']['scheduled_by_deadline'])
        self.assertEqual(result['optimistic']['owners']['a']['reserved_hours'], 0)

    def test_split_shift_and_shared_dependency(self):
        data = example([task('x', 'a', 2, 2), task('y', 'a', 1, 1, ['x']),
                        task('z', 'b', 1, 1, ['x'])], ['y', 'z'])
        data['calendars']['a'] = [[stamp(11), stamp(13), 0], [stamp(9), stamp(10), 0]]
        case = plan.analyze(data)['options']['demo']['optimistic']
        self.assertEqual(case['tasks'][0]['blocks'], [[stamp(9), stamp(10)], [stamp(11), stamp(12)]])
        self.assertEqual(len(case['tasks']), 3)
        self.assertEqual(case['finish'], stamp(13))

    def test_rejects_cycles_unknowns_and_malformed_estimates(self):
        for tasks in [[task('x', 'a', 1, 1, ['y'])], [task('x', 'a', 1, 1, ['x'])],
                      [task('x', 'a', 2, 1)], [task('x', 'a', .75, 2)], [task('x', 'z', 1, 1)],
                      [task('x', 'a', True, 2)], [task('x', 'a', 1, 1), task('x', 'b', 1, 1)]]:
            with self.subTest(tasks=tasks), self.assertRaises(ValueError):
                plan.analyze(example(tasks, ['x']))

    def test_rejects_calendar_mistakes(self):
        for row in [[stamp(11), stamp(10), 0], [stamp(11), stamp(14), 4],
                    ['2026-04-03T11:15', stamp(13), 0], [stamp(9), stamp(12), 0]]:
            data = example([task('x', 'a', 1, 1)], ['x'])
            data['calendars']['a'].append(row)
            with self.subTest(row=row), self.assertRaises(ValueError):
                plan.analyze(data)

    def test_duplicate_json_field(self):
        with self.assertRaises(ValueError):
            json.loads('{"tasks": [], "tasks": []}', object_pairs_hook=plan.unique)
