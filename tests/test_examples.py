"""Independently recompute the worked decisions and check that the guides still state them."""
from fractions import Fraction as F
import itertools
import json
import math
import re
import shlex
import subprocess
import sys
import unittest

from test_bundle import DOCS, ROOT, SK


def genre(n):
    target, = (SK/'game-design'/'genres').glob(f'{n:02d}-*.md')
    return DOCS[target]


def at_least_one(population, useful, hand):
    # Enumerate hands independently of the binomial-coefficient formula in the playbooks.
    choices = list(itertools.combinations(range(population),hand))
    return sum(any(i < useful for i in cards) for cards in choices)/len(choices)


class Playbooks(unittest.TestCase):
    def test_action(self):
        advantage=24-14
        self.assertIn(f'{advantage} ticks of advantage',genre(1))
        self.assertIn(f'{advantage-8} ticks before',genre(1))
        self.assertGreater(12,advantage)

    def test_platformer(self):
        t=F(2,5)
        gravity=2*2/(t*t)
        velocity=gravity*t
        self.assertIn(f'{gravity} units/s²',genre(2))
        self.assertIn(f'{velocity} units/s',genre(2))
        self.assertIn(f'{float(2*t*6)} units',genre(2))

    def test_shooter(self):
        for damage in (24,26):
            elapsed=.15+(math.ceil(100/damage)-1)*60/600
            self.assertIn(f'{elapsed:.2f} s',genre(3))

    def test_roguelite(self):
        self.assertIn(f'{3*(3*70 + 2*20 + 90):,} seconds',genre(4))
        for total in (10,20):
            self.assertIn(f'{at_least_one(total,2,3):.1%}',genre(4))

    def test_rpg(self):
        earned=4*35+2*50
        self.assertEqual(earned,90+150)
        self.assertIn(f'{earned} XP',genre(5))
        self.assertIn(f'{90+150-(4*35+50)} XP short',genre(5))

    def test_tactics(self):
        attacks=[(.9,6),(.6,10)]
        self.assertIn(f'{attacks[0][0]*attacks[0][1]:.1f} expected damage',genre(6))
        for hp,winner in [(6,0),(9,1)]:
            chance=[p if d>=hp else 0 for p,d in attacks]
            self.assertEqual(chance.index(max(chance)),winner)
        self.assertIn('90% kill probability versus 60%',genre(6))

    def test_strategy(self):
        for lost_per_second in [0,1]:
            payback=30+(120+lost_per_second*30)//3
            self.assertIn(f'{payback} s',genre(7))
            self.assertGreater(payback,65)

    def test_tower_defense(self):
        ticks=list(range(4,10*8//2,8))
        self.assertEqual(ticks,[4,12,20,28,36])
        self.assertIn(f'{ticks[-1]/10:.1f} give five possible hits',genre(8))
        self.assertIn(f'{10*len(ticks)} damage',genre(8))

    def test_deckbuilder(self):
        for total in (20,24):
            self.assertIn(f'{at_least_one(total,3,5):.1%}',genre(9))

    def test_lamps(self):
        states={frozenset()}
        for switch in ({1,2},{2,3}):
            states |= {state.symmetric_difference(switch) for state in states}
        self.assertEqual(len(states),4)
        self.assertTrue(all(len(s)%2==0 for s in states))
        for state in states-{frozenset()}:
            self.assertIn('{'+','.join(map(str, sorted(state)))+'}',genre(10))
        self.assertIn('all three is unreachable',genre(10))

    def test_ferry(self):
        before,after=[min(18,clerks*7,16) for clerks in (2,3)]
        self.assertEqual((before,after),(14,16))
        self.assertIn(f'net loss of {7-3*(after-before)} per hour',genre(11))

    def test_farming(self):
        for scale in (1,2):
            self.assertIn(f'{720-100-160*scale-90-110} s',genre(12))
        days=list(range(2+4,13,3))
        self.assertEqual(days,[6,9,12])
        self.assertIn(f'net is {len(days)*8-9}',genre(12))

    def test_survival(self):
        for storm in (1,2):
            allowance=100-6*4-6*4*storm-10
            self.assertIn(f'{allowance//6} minutes',genre(13))

    def test_automation(self):
        inputs,outputs=60//6*3,60//6*2
        delivered=min(90//inputs*outputs,45)
        self.assertIn(f'{3*outputs} plates/min',genre(14))
        self.assertIn(f'{delivered} plates/min',genre(14))

    def test_narrative(self):
        counts=[2**n for n in range(6)]
        self.assertIn(f'{counts[-1]} leaves and {sum(counts)} total nodes',genre(15))

    def test_horror(self):
        moving=28/4
        gap=9-moving*(5-4)
        self.assertIn(f'{gap/5:.1f} s',genre(16))
        self.assertLess(gap/5,1.5)
        self.assertLess(moving+1.5,9/(5-4))

    def test_idle(self):
        rate=180/(120/3)/.2
        self.assertIn(f'{rate:.1f} units/s',genre(17))
        self.assertIn(f'{12*min(2,3)*3600:,}',genre(17))

    def test_braking(self):
        for acceleration in (3,5):
            travel=(20+10)/2*(20-10)/acceleration
            self.assertIn(f'{int(travel)} m',genre(18))
            self.assertGreater(travel+.5*20,35)

    def test_rhythm(self):
        error=2072-40-2000
        self.assertIn(f'+{error} ms',genre(19))
        self.assertLessEqual(abs(error),35)
        self.assertEqual([abs(t-40-2000)<=35 for t in (2004,2005,2075,2076)],[False,True,True,False])

    def test_party(self):
        self.assertIn(f'{25*(6-1)} seconds',genre(20))
        self.assertIn(f'{20+6*5}-second cycle',genre(20))

    def test_team_arena(self):
        for fraction in (1,.5):
            cost=(8+6+8)*6*fraction
            self.assertIn(f'{cost/180:.1%}',genre(21))

    def test_open_world(self):
        self.assertIn(f'{720//4} seconds',genre(22))
        self.assertIn(f'{720//12} s',genre(22))
        self.assertIn(f'{24//12} s of preview instead of {24//4}',genre(22))


class CrossChecks(unittest.TestCase):
    def test_production_capacity_and_tradeoff(self):
        text=DOCS[SK/'game-director'/'production'/'scope-and-risk.md']
        capacity=15*5-20
        for rooms in (8,5):
            low,high=15+rooms*4,15+rooms*7
            self.assertIn(f'{low}–{high} h',text)
            self.assertEqual(high<=capacity,rooms==5)
        self.assertIn(f'{capacity} h',text)

    def test_level_exit_denominators_and_time(self):
        text=DOCS[SK/'game-design'/'references'/'04-difficulty-and-pacing.md']
        for outcome in (f'{36/90:.0%}',f'{42/54:.1%}',f'{(36+30)/100:.0%}',f'{900-180-70-300} ms'):
            self.assertIn(outcome,text)
        self.assertEqual((100-90)+(54-42)+(42-30),100-36-30)

    def test_coupon_completion_and_risk(self):
        text=DOCS[SK/'game-business'/'references'/'03-f2p-monetization-design.md']
        for p in [F(1,20),F(1,100)]:
            # Work backwards through the number of distinct items still missing.
            expected=sum(1/(p*F(remaining,5)) for remaining in range(1,6))
            self.assertIn(f'{float(expected):,.2f}',text)

    def test_exact_day_interpolation_and_net(self):
        text=DOCS[SK/'game-business'/'references'/'05-kpis-and-metrics.md']
        anchors=[(1,F(40,100)),(7,F(18,100)),(28,F(8,100)),(90,F(4,100))]
        total=F(1)
        for (start,a),(end,b) in zip(anchors,anchors[1:]):
            window=sum(a+(b-a)*F(day-start,end-start) for day in range(start,end))
            self.assertIn(f'{float(window):.2f}',text)
            total+=window
        self.assertIn(f'{float(total):.2f} days',text)
        for factor in (F(1),F(7,10)):
            self.assertIn(f'${float(total*F(15,100)*factor):.2f}',text)
        self.assertIn(f'{10000*18*95*70//10000:,}',text)

    def test_material_color_encoding(self):
        text=DOCS[SK/'game-art'/'references'/'12-materials-pbr-and-tech-art.md']
        def byte(linear):
            return round(255*(1.055*linear**(1/2.4)-.055))
        self.assertIn(f'{byte(.02)}–{byte(.05)}',text)
        self.assertIn(f'about {byte(.5)}',text)

    def test_all_documented_calculator_commands(self):
        allowed={p.resolve() for p in SK.glob('*/scripts/*.py')}
        ran=set()
        for path,body in DOCS.items():
            base=SK/path.relative_to(SK).parts[0] if path.is_relative_to(SK) else ROOT
            for line in re.findall(r'^python (.+)$',body,re.MULTILINE):
                if line=='-B tests/verify.py' or line.startswith('tools/install.py '):
                    continue
                args=shlex.split(line)
                target=(base/args[0]).resolve()
                self.assertIn(target,allowed)
                self.assertFalse({'-o','--output'} & set(args))
                self.assertFalse(any(arg.startswith('--output=') or arg.startswith('-o') for arg in args))
                case=(base, line)
                if case in ran:
                    continue
                ran.add(case)
                proc=subprocess.run([sys.executable,'-B','-I','-S','-X','utf8',*args],cwd=base,
                                    capture_output=True,encoding='utf-8',timeout=30)
                self.assertEqual(proc.returncode,0,f'{path.name}: {line}\n{proc.stderr}')
                if target.name=='balance.py':
                    self.assertTrue(proc.stdout.startswith('id,'))
                    self.assertGreaterEqual(len(proc.stdout.splitlines()),2)
                else:
                    self.assertTrue(json.loads(proc.stdout))
        self.assertGreaterEqual(len(ran),16)
