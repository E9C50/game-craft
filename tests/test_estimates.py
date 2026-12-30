"""Screen, material, economics, uncertainty and command-line checks."""
from decimal import Decimal as D
from fractions import Fraction
import json
import math
import subprocess
import sys
import unittest

from test_tools import ROOT, EX, art, balance, biz, cli, flow


class ArtBudget(unittest.TestCase):
    def run_tool(self,*args):
        return json.loads(cli(art,*args))

    def test_letterboxing(self):
        r = self.run_tool('fit','320x180','1366x768')
        self.assertEqual((r['integer_scale'],r['padding_ltrb_px']), (4,[43,24,43,24]))
        self.assertEqual(r['image_px'], [1280,720])

    def test_smaller_target_and_odd_padding(self):
        self.assertIsNone(art.fit((320,180),(319,500))['integer_scale'])
        self.assertFalse(art.fit((320,180),(320,179))['fits'])
        self.assertEqual(art.fit((320,180),(641,363))['padding_ltrb_px'], [0,1,1,2])

    def test_fit_is_maximal_and_centered(self):
        for w in range(1, 36):
            for h in range(1, 29):
                r = art.fit((5,3), (w,h))
                if not r['fits']:
                    self.assertTrue(w < 5 or h < 3)
                    continue
                k = r['integer_scale']
                x,y,right,bottom = r['padding_ltrb_px']
                self.assertEqual((5*k+x+right, 3*k+y+bottom), (w,h))
                self.assertTrue((k+1)*5 > w or (k+1)*3 > h)
                self.assertIn(right-x,(0,1))
                self.assertIn(bottom-y,(0,1))

    def test_partial_blocks_and_one_dimensional_mips(self):
        self.assertEqual(art.texture((5,3),'4x4-8',True)['level_bytes'],[16,8,8])
        self.assertEqual(art.texture((1,9),'r8',True)['level_bytes'],[9,4,2,1])
        self.assertEqual(art.texture((1,1),'4x4-16',True)['level_bytes'],[16])
        self.assertEqual(art.texture((2,3),'rgba8',False)['total_bytes'],24)

    def test_mip_chain_and_units(self):
        a = self.run_tool('texture','2048x2048','4x4-16','--mips')
        self.assertEqual((a['total_bytes'],len(a['level_bytes'])), (5592432,12))
        self.assertEqual(a['level_bytes'][-3:], [16,16,16])
        self.assertAlmostEqual(a['total_MiB'],5592432/2**20)

    def test_orthographic_and_style_calibration(self):
        for n in (720,1080):
            a = self.run_tool('project',f'1920x{n}','1.6','--span','12')
            self.assertEqual(a['px_per_world_unit'], n/12)
            self.assertEqual(a['projected_height_px'], {720:96,1080:144}[n])

    def test_perspective_and_distance(self):
        for depth,expected in [(18,179),(22.4,144),(27,119)]:
            r = art.project((1920,1080),1.6,fov=30,depth=depth)
            self.assertEqual(round(r['projected_height_px']),expected)
        a = self.run_tool('project','1920x1080','1.8','--fov','50','--depth','12')
        self.assertEqual(round(a['projected_height_px']),174)
        self.assertAlmostEqual(art.project((2,100),2,fov=90,depth=5)['projected_height_px'],20)

    def test_srgb_without_rounding(self):
        self.assertEqual(self.run_tool('contrast','000000','#FFFFFF')['ratio'],21)
        self.assertEqual(self.run_tool('contrast','AAbbee','aabbee')['ratio'],1)
        a = self.run_tool('contrast','777777','ffffff')['ratio']
        self.assertAlmostEqual(a,4.478089453577214)
        self.assertLess(a,4.5)
        self.assertGreater(self.run_tool('contrast','767676','FFFFFF')['ratio'],4.5)

    def test_transfer_function_transition(self):
        for byte, linear in [(10,10/255/12.92),(11,((11/255+.055)/1.055)**2.4)]:
            a = art.contrast((byte,)*3, (0,)*3)
            self.assertAlmostEqual(a['lighter_luminance'],linear,places=12)
            self.assertEqual(a,art.contrast((0,)*3, (byte,)*3))

    def test_invalid_inputs(self):
        cases = ['fit 0x5 20x80','fit 20X5 20x80','texture 4x4 4x4-4',
                 'texture 1.5x4 r8','project 120x60 2 --span -1','project 2x2 3 --depth 5',
                 'project 2x2 3 --span 3 --fov 40 --depth 8','project 2x2 3 --fov 180 --depth 1',
                 'project 2x2 3 --span nan','project 2x2 3 --span 1e-100',
                 'contrast FFF 000','contrast ffffff00 000000','contrast xyzxyz 000000']
        for s in cases:
            with self.subTest(case=s):
                cli(art,*s.split(),error=True)


class BusinessMath(unittest.TestCase):
    def test_break_even_and_currency(self):
        r = json.loads(cli(biz,'breakeven','--price','12','--fixed','42000','--variable',
                           '.50','--fee','.25','--refunds','.05'))
        self.assertEqual(D(r['contribution_per_order']), D('8.05'))
        self.assertEqual(D(r['expected_receipts_per_order']), D('8.55'))
        self.assertEqual(r['initial_orders_to_cover_fixed_cost'],5218)

    def test_integer_rounding_and_no_margin(self):
        for price, fixed, fee, refunds, variable, expected in (
                ('0.3', '0.9', '0','0','0',3), ('0.3','0.900000000001','0','0','0',4),
                ('10','0','0','0','1',0), ('10','5','1','0','0',None),
                ('12','100','0','1','0.2',None), ('1','1','0','0','1',None)):
            r=biz.breakeven(*map(D,(price,fixed,fee,refunds,variable)))
            self.assertEqual(r['initial_orders_to_cover_fixed_cost'],expected)
            self.assertEqual(r['positive_contribution'],expected is not None)

    def test_minimal_integer_orders(self):
        for f in ['.01','.2','.45','.75','1']:
            for r in ['.05','.5','1']:
                actual=biz.breakeven(D('3.99'),D('9999.56'),D(f),D(r),D('.105'))
                unit=Fraction('3.99')*(1-Fraction(f))*(1-Fraction(r))-Fraction('.105')
                n=actual['initial_orders_to_cover_fixed_cost']
                if unit<=0:
                    self.assertIsNone(n)
                else:
                    self.assertLess((n-1)*unit,Fraction('9999.56'))
                    self.assertGreaterEqual(n*unit,Fraction('9999.56'))

    def test_planning_example(self):
        r=json.loads(cli(biz,'plan','0.40','0.45','--power','0.8'))
        self.assertEqual((r['approximate_per_arm'],r['total_equal_allocation']),(1534,3068))
        self.assertFalse(r['sparse_expected_counts'])
        self.assertGreater(biz.plan(.4,.45,.9)['approximate_per_arm'],1534)
        self.assertGreater(biz.plan(.4,.43,.8)['approximate_per_arm'],1534)
        self.assertEqual(biz.plan(.45,.4,.8)['approximate_per_arm'],1534)
        self.assertTrue(biz.plan(.001,.5,.8)['sparse_expected_counts'])

    def test_newcombe_example(self):
        a=json.loads(cli(biz,'compare',640,1600,720,1600))
        self.assertAlmostEqual(a['difference_pp'],5)
        self.assertAlmostEqual(a['relative_change_fraction'],.125)
        self.assertEqual([round(x,2) for x in a['difference_95pct_interval_pp']],[1.57,8.41])
        self.assertFalse(a['small_cell'])

    def test_null_baseline_and_extreme_effect(self):
        a=biz.compare(0,30,30,30)
        self.assertIsNone(a['relative_change_fraction'])
        self.assertTrue(a['small_cell'])
        self.assertEqual(a['difference_pp'],100)
        self.assertAlmostEqual(a['difference_95pct_interval_pp'][1],100)
        self.assertGreater(a['difference_95pct_interval_pp'][0],0)

    def test_group_reversal_and_interval_limits(self):
        for a in range(6):
            for b in range(8):
                x=biz.compare(a,5,b,7)
                y=biz.compare(b,7,a,5)
                lo,hi=x['difference_95pct_interval_pp']
                self.assertTrue(-100<=lo<=x['difference_pp']<=hi<=100)
                self.assertAlmostEqual(-lo,y['difference_95pct_interval_pp'][1])
                self.assertAlmostEqual(-hi,y['difference_95pct_interval_pp'][0])

    def test_invalid_counts_rates_and_costs(self):
        cases=['plan .4 .4','plan .1 1','plan 0 .4','plan .1 nan','plan .1 .2 --power .5',
               'plan .1 .2 --power 1', 'plan .4 .400000000001','compare 0 0 1 6',
               'compare 1 2 9 8','compare 1 2 0.5 1','compare 2 10 -1 2','compare 1 4 2 1000000000001']
        base='breakeven --price 5 --fixed 100 --variable 1 --fee .2 --refunds .1'
        for flag,value in [('--fee','30'),('--refunds','-2'),('--price','nan'),('--variable','-0.01'),
                           ('--price','1e15'),('--fixed','0.0000000000001'),('--price','1_0')]:
            args=base.split()
            args[args.index(flag)+1]=value
            cases.append(' '.join(args))
        for case in cases:
            with self.subTest(case=case):
                cli(biz,*case.split(),error=True)


class RealProcesses(unittest.TestCase):
    def test_tools_run_without_an_import_path_or_external_packages(self):
        for module,args,term in [
                (balance,['combat',str(EX/'combat.csv')],'threshold'),
                (flow,[str(EX/'level-flow.csv'),'--as-of','2026-01-03T00:00:00Z'],'clear_without_cue'),
                (art,['fit','320x180','1366x768'],'1280'),
                (biz,['plan','.4','.45'],'1534')]:
            with self.subTest(tool=module.__name__):
                c=subprocess.run([sys.executable,'-I','-B','-S','-X','utf8',module.__file__,*args],
                                 cwd=ROOT,capture_output=True,encoding='utf-8',timeout=30)
                self.assertEqual(c.returncode,0,c.stderr)
                self.assertIn(term,c.stdout)
                self.assertFalse(c.stderr)
