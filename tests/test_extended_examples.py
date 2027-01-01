"""Recalculate the extended guides using only their stated assumptions and the standard library."""
from fractions import Fraction as F
from itertools import combinations, product
import math
import re
import unittest

from test_bundle import DOCS, SK
from test_examples import genre


def guide(parent, pattern):
    path, = (SK/parent).glob(pattern)
    return DOCS[path]


class PlaybookChecks(unittest.TestCase):
    def test_fifth_round_requires_reload(self):
        shots = [F(15, 100)]
        for i in range(1, 5):
            shots.append(shots[-1] + (F(6, 5) if i % 4 == 0 else F(60, 600)))
        for damage in [24, 26]:
            end = next(t for count, t in enumerate(shots, 1) if count*damage >= 100)
            self.assertIn(f'{float(end):.2f} s', genre(3))
        self.assertIn(f'{.8**4:.2%}', genre(3))

    def test_late_retarget_and_resale(self):
        # Simulate the tower in tenths of a second. An event exactly at exit loses.
        for delay, alive in [(0, 0), (4, 10), (5, 10)]:
            hp = [30, 30]
            tick = 4
            for index, exit_tick in enumerate([40, 48]):
                while hp[index] > 0 and tick < exit_tick:
                    hp[index] -= 10
                    tick += 8
                tick += delay
            self.assertEqual(sum(hp), alive)
        self.assertIn('3.3, 4.1 and 4.9', genre(8))
        self.assertIn(f'leaving {15+60*70//100}', genre(8))

    def test_distinct_mulligan_positions(self):
        placements = list(combinations(range(20), 3))
        good = lambda count: sum(min(row) < count for row in placements) / len(placements)
        self.assertIn(f'{good(10):.2%}', genre(9))
        self.assertGreater(good(10), 1-(1-good(5))**2)

    def test_idle_rounding_and_order(self):
        exact = [10 * F(115, 100)**k for k in range(4)]
        charges = [math.ceil(x) for x in exact]
        self.assertIn(' + '.join(map(str, charges)) + f' = {sum(charges)}', genre(17))
        self.assertIn(f'gives {math.ceil(sum(exact))} after rounding', genre(17))
        self.assertIn(f'{120/12-120/13:.2f} seconds earlier', genre(17))

    def test_every_neighbor_exchange_and_underlying_targets(self):
        text = genre(24)
        board = re.search(r'```text\n([A-E\n]+)```', text)[1].splitlines()
        self.assertEqual([len(r) for r in board], [5]*5)
        pos = list(product(range(1, 6), repeat=2))
        cells = dict(zip(pos, ''.join(board)))
        windows = [tuple((r+i*dr, c+i*dc) for i in range(3))
                   for r,c in pos for dr,dc in ((0, 1), (1, 0))
                   if (r+2*dr, c+2*dc) in cells]

        def cleared(grid):
            return {p for window in windows if len({grid[q] for q in window}) == 1 for p in window}

        self.assertFalse(cleared(cells))
        pairs = [(a, b) for a, b in combinations(pos, 2) if math.dist(a, b) == 1]
        self.assertIn(f'{len(pairs)} candidates', text)
        moves = {}
        for a, b in pairs:
            grid = cells.copy()
            grid[a], grid[b] = grid[b], grid[a]
            line = cleared(grid)
            if line:
                moves[a,b] = line
                r,c = min(line)
                self.assertEqual(line, {(r,c+i) for i in range(3)})
                label = f'{a} with {b}'.replace(', ', ',')
                self.assertIn(f'| {label} | Row {r}, columns {c}–{c+2}, {grid[r,c]} |', text)
        self.assertEqual(len(moves), len(re.findall(r'^\| \(\d,\d\) with ', text, re.M)))
        self.assertEqual(len(moves), 4)
        self.assertEqual(sum((4,3) in line for line in moves.values()), 2)
        self.assertEqual(sum({(4,3), (4,4)} <= line for line in moves.values()), 1)

    def test_merge_mass_and_first_arrival(self):
        units = [1]
        for _ in range(4):
            units.append(units[-1]+units[-1])
        self.assertEqual(sum(units[k-1] for k in (3, 2, 1, 1)), units[3])
        for count in (units[4], units[4]-1, units[2]):
            self.assertIn(f'{20*count} seconds', genre(24))

    def test_target_guarantee_distribution(self):
        # Accumulate the mass of each success and round sessions on each path.
        remain, outcomes = F(1), {}
        for k in range(1, 11):
            outcomes[k] = remain * (F(1,10) if k < 10 else 1)
            remain -= outcomes[k]
        self.assertEqual(remain, 0)
        self.assertIn(f'{float(outcomes[10]):.2%}', genre(25))
        for batch in (1, 2):
            avg = sum(math.ceil(k/batch)*p for k,p in outcomes.items())
            self.assertIn(f'{float(avg):.3f}', genre(25))
        def quantile(q):
            return next(i for i in outcomes if sum(outcomes[j] for j in outcomes if j <= i) >= q)
        self.assertEqual([quantile(F(1,2)), quantile(F(9,10))], [7, 10])

    def test_reserved_shop_copies(self):
        def seen(total, desired):
            miss = F(1)
            for i in range(5):
                miss *= F(total-desired-i, total-i)
            return 1-miss
        for n in (10, 5, 2):
            self.assertIn(f'{float(seen(50,n)):.2%}', genre(26))
        self.assertGreater(seen(45,5), seen(50,5))
        settle = lambda gold: gold + min(gold//10, 3) + 5
        self.assertIn(f'saver has {settle(20)} and the refresher has {settle(18)}', genre(26))
        self.assertEqual(settle(23) - settle(21), 2)

    def test_one_role_per_person(self):
        options = []
        for switches in range(4):
            d, s, scouts = 12+switches, 18-switches, 60
            self.assertEqual(d+s+scouts, 90)
            groups = 0
            while d and s and scouts >= 3:
                groups += 1
                d, s, scouts = d-1, s-1, scouts-3
            self.assertEqual(5*groups+d+s+scouts, 90)
            options.append(groups)
        self.assertEqual(options, [12, 13, 14, 15])
        self.assertIn(f'Only {5*options[0]} of the 90 arrivals', genre(27))
        self.assertIn(f'{options[-1]} groups can form, serving {5*options[-1]}', genre(27))

    def test_transfers_cancel(self):
        daily = 1000*80 - 25000 - 20000 - 5000 + 200000 - 200000
        for n in (daily, 7*daily):
            self.assertIn(f'{n:,}', genre(27))

    def test_punish_time_distance_and_tie(self):
        text = genre(28)
        def hit(contact, startup, gap_cm, reach_cm, delay=0):
            return contact + 14 + delay + math.ceil(max(0, gap_cm-reach_cm)/5) + startup
        early = hit(11, 5, 100, 110)
        late = hit(13, 5, 100, 110)
        self.assertIn(f'first hits at {early}', text)
        self.assertIn(f'can hit at {late}', text)
        self.assertEqual(hit(13, 5, 100, 110, delay=1), 33)
        self.assertEqual(hit(11, 9, 135, 160), 34)
        self.assertGreater(hit(11, 5, 135, 110), 33)
        self.assertIn(f'falls short by {(135-110)/100:.2f} m', text)

    def test_visibility_breaks_and_slow_route(self):
        def update(meter, ticks, rate):
            return min(100, max(0, meter+F(ticks*rate, 60)))
        first = update(0, 60*4//2, 40)
        rest = update(first, 120, -20)
        self.assertIn(f'meter reaches {first}', genre(29))
        self.assertIn(f'reduce it to {rest}', genre(29))
        self.assertLess(update(rest, 89, 40), 100)
        self.assertEqual(update(rest, 90, 40), 100)
        self.assertLess(100/40, 4/1.5)
        self.assertIn(f'{4/1.5:.2f} seconds', genre(29))

class ProductionExamples(unittest.TestCase):
    def test_iteration_hours(self):
        text = guide('game-director', 'production/agile-iteration.md')
        work = [int(v) for v in re.findall(r'^\| [^|]+ \| (\d+) h \|', text, re.M)]
        self.assertEqual(sum(work), 20-3-4-2)
        self.assertIn(f'{sum(work)} h of feature work', text)

    def test_contact_and_exposure_sheet(self):
        text = guide('game-art', 'references/07-*.md')
        walk = re.findall(r'^\| (\d+) \| (\d+) ms \| ([\d.]+) m \|', text, re.M)
        self.assertEqual(len(walk), 8)
        for tick, ms, distance in walk:
            self.assertEqual(int(ms), F(1000*int(tick),60))
            self.assertEqual(F(distance), F(2*int(tick),60))
        drawing = re.findall(r'^\| ([A-G])[^|]*\| \[(\d+),(\d+)\) \|', text, re.M)
        covered = [(letter,k) for letter,start,end in drawing for k in range(int(start),int(end))]
        self.assertEqual([k for _,k in covered], list(range(18)))
        active = [k for key,k in covered if key=='D']
        self.assertEqual(active, [6,7,8])
        self.assertTrue(set(active).isdisjoint(range(0,18,60//12)))

    def test_tail_hidden_by_percentile(self):
        text = guide('game-art', 'references/17-*.md')
        data = [16]*19+[45]
        self.assertEqual(data[math.ceil(.95*len(data))-1], 16)
        self.assertIn(f'{sum(data)} ms', text)
        self.assertIn(f'{sum(data)/len(data):.2f} ms', text)
        self.assertIn(f'{1000*len(data)/sum(data):.2f} frames per second', text)

    def test_neutral_card_and_interface(self):
        text = guide('game-art', 'references/19-*.md')
        luminance = .18 * 1000 * math.cos(math.radians(60))/math.pi
        f0 = ((1.5-1)/(1.5+1))**2
        at75 = f0+(1-f0)*(1-math.cos(math.radians(75)))**5
        self.assertIn(f'{luminance:.2f} cd/m²', text)
        self.assertIn(f'{at75:.3f} at 75°', text)

    def test_air_and_visibility(self):
        text = guide('game-art', 'references/19-*.md')
        # Propagate one meter at a time through a uniform medium.
        a,b = 10,2
        for _ in range(30):
            a,b = [3+(v-3)*math.exp(-.04) for v in [a,b]]
        for value in [a, b, a-b]:
            self.assertIn(f'{value:.3f}', text)
        self.assertIn(f'{(a-b)/8:.2%}', text)
        self.assertIn(f'{math.log(2)/.04:.2f} m', text)
        self.assertIn(f'{math.log(2)/30:.4f} per meter', text)

    def test_heatmap_and_absence_model(self):
        text = guide('game-business', 'references/09-*.md')
        for visitors, failed in [(240,24), (40,12), (4,2)]:
            self.assertIn(f'| {visitors} | {failed} | {failed/visitors:.0%} |', text)
        positives, alerts, tp = 200,150,90
        self.assertIn(f'{tp}/{alerts} = {tp/alerts:.0%}', text)
        self.assertIn(f'{tp}/{positives} = {tp/positives:.0%}', text)
        self.assertIn(f'{alerts-tp} flagged people', text)
