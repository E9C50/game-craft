"""Compare independent contact geometry, valid exports and intentionally broken handoffs."""
import base64
import copy
import json
import math
from pathlib import Path
import random
import struct
import subprocess
import sys
import tempfile
import unittest

from test_tools import SK, load

probe = load('deformation_audit', 'art')
skin = load('skin_audit', 'art')
samples = SK / 'game-art' / 'examples'
strip = samples / 'strip.gltf'
trace = samples / 'platform.json'


class MotionSamples(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(trace.read_text('utf8'))
        self.boot, self.hem, self.border, self.sleeve, self.hand = self.doc['probes']

    def test_declared_outcomes(self):
        result = probe.audit(self.doc)
        self.assertTrue(result['pass'])
        boot, hem, edge, sleeve, hand = result['probes']
        self.assertAlmostEqual(boot['peak_slide_mm'], 1, places=7)
        self.assertEqual(boot['peak_gap_tick'], 21)
        self.assertEqual(hem['closest_at_tick'], 20.5)
        self.assertEqual(hem['min_margin_mm'], 2)
        self.assertEqual(hem['min_raw_clearance_mm'], 6)
        self.assertAlmostEqual(edge['max_strain_pct'], 5)
        self.assertEqual(sleeve['settled_from_tick'], 26)
        self.assertAlmostEqual(hand['peak_position_mm'], 160*math.sin(math.pi/360), places=6)
        self.assertAlmostEqual(hand['peak_angle_deg'], 1, places=6)
        self.assertEqual(hand['peak_unreachable_mm'], 0)
        self.assertEqual(hand['peak_angle_tick'], 22)

    def test_grip_goal_subtracts_rotated_offset_and_handles_sign(self):
        s = math.sqrt(0.5)
        # A 90 degree local rotation about X followed by a world Z quarter turn
        # has a noncommuting product. The wrist-to-contact vector points along Y.
        self.hand['grip_in_wrist_xyzw'] = [s, 0, 0, s]
        self.hand['samples'] = [[t, [0, 0, 0], [0, y, 0], [0, 0, s, s],
                                [0, y + 80, 0], [sign * 0.5] * 4]
                               for t, y, sign in [(8, 580, 1), (9, 60, -1)]]
        res = probe.grip(dict(self.hand, max_position_mm=0, max_angle_deg=0))
        self.assertTrue(res['pass'])
        self.assertAlmostEqual(res['peak_angle_deg'], 0)
        self.assertAlmostEqual(res['peak_position_mm'], 0)
        self.assertAlmostEqual(res['peak_unreachable_mm'], 0)

    def test_too_near_and_too_far_even_though_marker_matches(self):
        self.hand['samples'] = [[t, [0, 0, 0], [x, 0, 0], [0, 0, 0, 1],
                                 [x + 80, 0, 0], [0, 0, 0, 1]]
                                for t, x in enumerate([510, 610, 0, 60])]
        result = probe.grip(self.hand)
        self.assertFalse(result['pass'])
        self.assertEqual(result['first_failed_tick'], 1)
        self.assertEqual(result['failed_by'], {'unreachable_mm': 1})
        self.assertEqual(result['peak_unreachable_mm'], 60)
        self.assertEqual(result['peak_unreachable_tick'], 2)
        self.assertEqual(result['peak_position_mm'], 0)

    def test_grip_twist_can_miss_without_a_position_error(self):
        self.hand['samples'] = [
            [30, [0, 0, 0], [510, 0, 0], [1, 0, 0, 0], [590, 0, 0], [0, 0, 0, 1]],
            [31, [0, 0, 0], [510, 0, 0], [0, 0, 0, 1], [593, 0, 0], [0, 0, 0, 1]]]
        r = probe.grip(self.hand)
        self.assertEqual(r['first_failed_tick'], 30)
        self.assertEqual(r['peak_angle_deg'], 180)
        self.assertEqual(r['peak_position_mm'], 3)
        self.assertEqual(r['failed_by'], {'angle_deg': 30, 'position_mm': 31})
        self.assertTrue(probe.grip(dict(self.hand, max_angle_deg=180, max_position_mm=3))['pass'])

    def test_bad_grip_frame_or_lengths(self):
        for k, v in [('grip_in_wrist_xyzw', [0, 0, 0, 0]), ('upper_mm', 0),
                     ('lower_mm', True), ('max_unreachable_mm', -1),
                     ('max_angle_deg', 181), ('grip_in_wrist_mm', [1, 2])]:
            with self.subTest(k=k, v=v), self.assertRaises(ValueError):
                probe.grip({**self.hand, k: v})

    def test_rotating_support_has_no_slide(self):
        # Generate marker positions with a plane rotation, independently of the
        # quaternion operation. Alternate quaternion signs to check equivalence.
        data = []
        for t in range(360):
            a = math.radians(t)
            s = -1 if t % 2 else 1
            q = [0, 0, s*math.sin(a/2), s*math.cos(a/2)]
            data.append([t, [t + 100*math.cos(a), 100*math.sin(a), 4*t], [t, 0, 4*t], q])
        self.boot.update(max_slide_mm=0, max_gap_mm=0, max_penetration_mm=0, samples=data)
        self.assertTrue(probe.contact(self.boot)['pass'])
        self.boot['samples'][90][1][0] += 3
        r = probe.contact(self.boot)
        self.assertEqual(r['first_failed_tick'], 90)
        self.assertAlmostEqual(r['peak_penetration_mm'], 3)

    def test_contact_signed_limits_and_first_violation(self):
        rows = [[t, [100 + x, y, 0], [0, 0, 0], [0, 0, 0, 1]]
                for t, x, y in [(0, 2, -1), (1, 0, 2), (2, 3, 0), (3, 4, 5), (4, 1, -3)]]
        result = probe.contact(dict(self.boot, samples=rows))
        self.assertFalse(result['pass'])
        self.assertEqual(result['first_failed_tick'], 2)
        self.assertEqual((result['peak_slide_mm'], result['peak_gap_mm'], result['peak_penetration_mm']), (4, 5, 3))

    def test_crossing_with_two_good_endpoints(self):
        self.hem['samples'] = [[10, [-100, 4, 0], [0, 0, 0], [0, 10, 0]],
                               [11, [100, 4, 0], [0, 0, 0], [0, 10, 0]]]
        result = probe.capsule(self.hem)
        self.assertIsNone(result['first_failed_tick'])
        self.assertEqual(result['first_failed_sweep_interval'], [10, 11])
        self.assertEqual(result['closest_at_tick'], 10.5)
        self.assertEqual(result['min_margin_mm'], -84)
        self.assertFalse(result['pass'])
        self.assertTrue(probe.capsule(dict(self.hem, mode='sampled'))['pass'])

    def test_outside_proxy_inside_margin(self):
        self.hem['samples'] = [[t, [82, 0, 0], [0, 0, 0], [0, 200, 0]] for t in (0, 1)]
        result = probe.capsule(self.hem)
        self.assertEqual(result['min_raw_clearance_mm'], 2)
        self.assertEqual(result['min_margin_mm'], -2)
        self.assertFalse(result['pass'])
        self.assertTrue(probe.capsule(dict(self.hem, extra_gap_mm=2))['pass'])

    def test_point_sphere_caps_and_parallel_segments(self):
        for start, end, axis, expected in [
                ((-3, 4, 0), (3, 4, 0), (0, 0, 0), 4),
                ((2, -4, 0), (2, 15, 0), (0, 10, 0), 2),
                ((3, 6, 0), (3, 6, 0), (0, 2, 0), 5),
                ((-4, 14, 0), (5, 14, 0), (0, 10, 0), 4),
                ((-4, -3, 0), (5, -3, 0), (0, 10, 0), 3),
                ((0, -2, 0), (0, -1, 0), (0, 10, 0), 1)]:
            distance, fraction = probe.sweep(start, end, axis)
            self.assertAlmostEqual(distance, expected)
            self.assertTrue(0 <= fraction <= 1)

    def test_swept_minimum_independent_geometric_bounds(self):
        rng = random.Random(7331)
        for _ in range(80):
            a, b, axis = [[rng.uniform(-100, 100) for _ in range(3)] for _ in range(3)]
            exact, t = probe.sweep(a, b, axis)
            # Dense sampling provides an upper bound. Between samples the
            # distance to a fixed closed set changes by at most the traveled distance.
            def distance(u):
                p = [start*(1-u) + end*u for start, end in zip(a, b)]
                projection = sum(p[i]*axis[i] for i in range(3))/sum(v**2 for v in axis)
                if projection < 0:
                    return math.hypot(*p)
                if projection > 1:
                    return math.dist(p, axis)
                return math.sqrt(max(0, sum(x*x for x in p) - projection**2*sum(x*x for x in axis)))
            bound = min(distance(i / 200) for i in range(201))
            self.assertAlmostEqual(distance(t), exact, places=6)
            self.assertLessEqual(exact, bound+1e-7)
            self.assertLessEqual(bound, exact + math.dist(a, b)/400 + 1e-7)
            self.assertAlmostEqual(exact, probe.sweep(b, a, axis)[0], places=6)

    def test_no_linear_guarantee_for_axis_change(self):
        self.hem['samples'][1][3][0] += 2
        with self.assertRaisesRegex(ValueError, 'constant axis'):
            probe.audit(self.doc)
        self.hem['mode'] = 'sampled'
        self.assertEqual(probe.audit(self.doc)['probes'][1]['mode'], 'sampled')

    def test_edge_rest_and_equality(self):
        self.border['samples'][2][2][0] = 196
        self.assertTrue(probe.edge(self.border)['pass'])
        self.border['samples'][2][2][0] -= .01
        self.assertEqual(probe.edge(self.border)['first_failed_tick'], 22)
        self.border['samples'][1][2][0] += .01
        self.assertEqual(probe.edge(self.border)['first_failed_tick'], 21)
        with self.assertRaises(ValueError):
            probe.edge(dict(self.border, rest_mm=0))

    def test_late_rebound_and_incomplete_observation(self):
        self.sleeve['samples'][-1][1] = -4
        self.assertIsNone(probe.settle(self.sleeve)['settled_from_tick'])
        self.sleeve['samples'].extend([[29, 0], [30, 1], [31, 1]])
        self.assertEqual(probe.settle(self.sleeve)['settled_from_tick'], 29)
        self.assertFalse(probe.settle(self.sleeve)['within_deadline'])
        with self.assertRaisesRegex(ValueError, 'coverage'):
            probe.settle(dict(self.sleeve, deadline_ticks=8))

    def test_peak_exceeds_limit_despite_settling(self):
        self.sleeve['samples'][0][1] = -13
        r = probe.settle(self.sleeve)
        self.assertFalse(r['pass'])
        self.assertTrue(r['within_deadline'])
        self.assertEqual(r['first_peak_violation_tick'], 22)

    def test_invalid_probes(self):
        for bad in [dict(self.doc, tick_hz=True), dict(self.doc, tick_hz=0),
                    dict(self.doc, probes=[]), dict(self.doc, probes=[self.boot, self.boot]),
                    dict(self.doc, typo=1), dict(self.doc, probes=[0])]:
            with self.assertRaises(ValueError):
                probe.audit(bad)
        for bad in [dict(self.boot, id=''), dict(self.boot, kind=[]), dict(self.hem, mode='unknown'),
                    dict(self.boot, normal_local=[0, 0, 0]), dict(self.hem, radius_mm=math.nan),
                    dict(self.hem, extra_gap_mm=math.inf), dict(self.sleeve, deadline_ticks=-1),
                    dict(self.boot, samples=[self.boot['samples'][0], self.boot['samples'][2]])]:
            with self.assertRaises(ValueError):
                probe.audit({'tick_hz': 60, 'probes': [bad]})
        self.boot['samples'][1][3] = [0, 0, 0, 0]
        with self.assertRaises(ValueError):
            probe.audit(self.doc)

    def test_reach_and_clearance_examples(self):
        a, b, d = .32, .26, .51
        self.assertAlmostEqual(.61 - a - b, .03)
        projection = (a*a - b*b + d*d)/(2*d)
        offset = math.sqrt(a*a - projection*projection)
        self.assertAlmostEqual(math.hypot(d - projection, offset), b)
        self.assertEqual((round(projection, 3), round(offset, 3)), (.289, .137))
        self.assertEqual(round((1.04-.98)*1000/(2*math.pi), 1), 9.5)
        self.assertLess(1.4 - 2*.12, 2*.60)
        self.assertEqual((6000/60, 6000/(60*4)), (100, 25))

class SkinExport(unittest.TestCase):
    def setUp(self):
        self.doc = json.loads(strip.read_text('utf8'))
        self.data = bytearray(base64.b64decode(self.doc['buffers'][0]['uri'].split(',')[1]))
        self.raw = self.doc['bufferViews'][1]['byteOffset']
        self.attrs = self.doc['meshes'][0]['primitives'][0]['attributes']

    def audit(self, limit=None):
        return skin.audit(self.doc, [self.data], limit)

    def buf(self):
        return skin.buffers(self.doc, None)

    def test_export_and_project_policy_are_distinct(self):
        a = skin.inspect_file(strip)
        self.assertTrue(a['pass'])
        self.assertIsNone(a['primitives'][0]['max_discarded_weight_on_valid_rows'])
        self.assertEqual(a['primitives'][0]['active_histogram'], {1: 4, 2: 2})
        self.assertEqual(a['primitives'][0]['vertices'], 6)
        b = skin.inspect_file(strip, 1)
        self.assertFalse(b['pass'])
        prim = b['primitives'][0]
        self.assertEqual(prim['first_vertex'], {'over_budget': 2})
        self.assertEqual(prim['affected_vertices'], {'over_budget': 2})
        self.assertEqual(prim['worst_discard_vertex'], 2)
        self.assertAlmostEqual(prim['max_discarded_weight_on_valid_rows'], 127/255)

    def test_fixture_middle_vertex_through_one_bend(self):
        # An independent calculation for this one fixture, not a general glTF player.
        def at(key, n, fmt):
            a = self.doc['accessors'][key]
            v = self.doc['bufferViews'][a['bufferView']]
            stride = v.get('byteStride', struct.calcsize('<' + fmt))
            offset = v.get('byteOffset', 0) + a.get('byteOffset', 0) + stride*n
            return struct.unpack_from('<' + fmt, self.data, offset)
        anim = self.doc['animations'][0]
        self.assertEqual(anim['channels'][0]['target'], {'node': 1, 'path': 'rotation'})
        sampler = anim['samplers'][0]
        vertex = at(self.attrs['POSITION'], 2, '3f')
        pivot = self.doc['nodes'][1]['translation']
        matrix = at(self.doc['skins'][0]['inverseBindMatrices'], 1, '16f')
        self.assertEqual(matrix[12:15], tuple(-v for v in pivot))
        self.assertEqual(at(self.attrs['JOINTS_0'], 2, '4B')[:2], (0, 1))
        w = at(self.attrs['WEIGHTS_0'], 2, '4B')
        self.assertEqual(w, (128, 127, 0, 0))
        for n, time in enumerate([0, .5, 1]):
            self.assertEqual(at(sampler['input'], n, 'f')[0], time)
            qx, qy, qz, qw = at(sampler['output'], n, '4f')
            self.assertEqual((qx, qy), (0, 0))
            angle = 2*math.atan2(qz, qw)
            self.assertAlmostEqual(math.degrees(angle), 30 if n == 1 else 0, places=5)
            x, y = vertex[0] - pivot[0], vertex[1] - pivot[1]
            moved = (pivot[0] + x*math.cos(angle) - y*math.sin(angle),
                     pivot[1] + x*math.sin(angle) + y*math.cos(angle), vertex[2])
            blended = tuple((a*w[0] + b*w[1])/255 for a, b in zip(vertex, moved))
            # With a one-bone budget only the static base survives.
            self.assertAlmostEqual(1000*math.dist(vertex, blended), 32.22551 if n == 1 else 0, places=4)
            if n == 1:
                self.assertAlmostEqual(1000*blended[0], -116.65942, places=4)
                self.assertAlmostEqual(1000*blended[1], 468.87255, places=4)

    def test_nonzero_and_unused_joint_indices(self):
        self.data[self.raw] = 2
        self.data[self.raw + 8 + 3] = 7
        self.data[self.raw + 2*8 + 1] = 0
        r = self.audit()['primitives'][0]
        self.assertEqual(r['first_vertex'], {'joint_out_of_range': 0, 'repeated_active_joint': 2})
        self.assertEqual(r['affected_vertices'], {'joint_out_of_range': 2, 'repeated_active_joint': 1})

    def test_byte_sum_and_zero(self):
        self.data[self.raw + 4] = 0
        self.data[self.raw + 8*2 + 5] = 128
        r = self.audit()['primitives'][0]
        self.assertEqual(r['affected_vertices'], {'unweighted': 1, 'weight_sum': 2})

    def bind_channel(self, key, fmt, rows):
        char = {5121: 'B', 5123: 'H', 5126: 'f'}[fmt]
        chunk = b''.join(struct.pack('<4' + char, *row) for row in rows)
        length = len(self.data)
        self.doc['bufferViews'].append({'buffer': 0, 'byteLength': len(chunk), 'byteOffset': length})
        self.doc['accessors'].append({'type': 'VEC4', 'count': len(rows), 'componentType': fmt,
                                      'bufferView': len(self.doc['bufferViews']) - 1,
                                      'normalized': key.startswith('WEIGHTS') and fmt != 5126})
        self.data.extend(chunk)
        self.attrs[key] = len(self.doc['accessors']) - 1
        return length

    def test_float_set_and_nonfinite_binary_values(self):
        rows = [(1, 0, 0, 0), (math.inf, 0, 0, 0), (0.1, 0.9, 0, 0),
                (1.2, -0.2, 0, 0), (math.nan, 0, 0, 0), (0.999, 0, 0, 0)]
        self.bind_channel('WEIGHTS_0', 5126, rows)
        r = self.audit()['primitives'][0]
        self.assertEqual(r['affected_vertices']['invalid_weight'], 3)
        self.assertEqual(r['affected_vertices']['weight_sum'], 4)
        self.assertEqual(r['first_vertex']['invalid_weight'], 1)

    def test_normalized_short_weights_and_joint_format(self):
        self.bind_channel('JOINTS_0', 5123, [(0, 1, 0, 0)]*6)
        offset = self.bind_channel('WEIGHTS_0', 5123, [(40000, 25535, 0, 0)]*6)
        self.assertTrue(self.audit(2)['pass'])
        self.data[offset] += 1
        self.assertEqual(self.audit()['primitives'][0]['first_vertex'], {'weight_sum': 0})

    def test_multiple_sets_are_checked_together(self):
        self.doc['nodes'] += [{} for _ in range(4)]
        self.doc['skins'][0]['joints'] += [3, 4, 5, 6]
        del self.doc['skins'][0]['inverseBindMatrices']
        self.bind_channel('JOINTS_0', 5121, [(0, 1, 2, 3)]*6)
        self.bind_channel('WEIGHTS_0', 5121, [(51, 51, 51, 51)]*6)
        off = self.bind_channel('JOINTS_1', 5121, [(4, 0, 0, 0)]*6)
        self.bind_channel('WEIGHTS_1', 5121, [(51, 0, 0, 0)]*6)
        self.assertTrue(self.audit(5)['pass'])
        m = self.audit(4)['primitives'][0]
        self.assertEqual((m['sets'], m['max_active']), (2, 5))
        self.assertEqual(m['affected_vertices'], {'over_budget': 6})
        self.assertAlmostEqual(m['max_discarded_weight_on_valid_rows'], .2)
        self.data[off] = 1
        self.assertEqual(self.audit()['primitives'][0]['first_vertex'], {'repeated_active_joint': 0})

    def test_skin_instance_grouping_and_index_domain(self):
        self.doc['nodes'].append({'mesh': 0, 'skin': 0})
        self.assertEqual(self.audit()['primitives'][0]['instances'], 2)
        self.doc['skins'].append({'joints': [0]})
        self.doc['nodes'][-1]['skin'] = 1
        result = self.audit()['primitives']
        self.assertEqual(len(result), 2)
        self.assertEqual(result[0]['affected_vertices'], {})
        self.assertEqual(result[1]['affected_vertices'], {'joint_out_of_range': 4})

    def test_rejects_incomplete_skin_attributes(self):
        for edit in [lambda x: x.pop('JOINTS_0'), lambda x: x.update(WEIGHTS_1=2),
                     lambda x: x.update(JOINTS_2=1, WEIGHTS_2=2),
                     lambda x: x.update(WEIGHTS_01=2), lambda x: x.update(WEIGHTS_0=-1)]:
            old = self.attrs.copy()
            edit(self.attrs)
            with self.assertRaises(ValueError):
                self.audit()
            self.attrs.clear()
            self.attrs.update(old)

    def test_rejects_invalid_or_unsupported_views(self):
        for table, idx, key, value in [
                ('bufferViews', 1, 'byteStride', 6), ('bufferViews', 1, 'byteLength', 11),
                ('bufferViews', 1, 'byteOffset', 4096), ('bufferViews', 1, 'extensions', {}),
                ('accessors', 1, 'normalized', True), ('accessors', 2, 'normalized', False),
                ('accessors', 2, 'count', 7), ('accessors', 2, 'sparse', {}),
                ('accessors', 2, 'bufferView', True), ('accessors', 2, 'byteOffset', 2),
                ('accessors', 4, 'count', 1), ('skins', 0, 'joints', [0, 0]),
                ('skins', 0, 'joints', [0, 11]), ('nodes', 2, 'mesh', -1)]:
            doc = copy.deepcopy(self.doc)
            doc[table][idx][key] = value
            with self.subTest(table=table, key=key, value=value), self.assertRaises(ValueError):
                skin.audit(doc, [self.data], 2)
        with self.assertRaises(ValueError):
            skin.parse(json.dumps(dict(self.doc, extensionsRequired=['example'])).encode())

    def test_complete_glb_and_bad_lengths(self):
        del self.doc['buffers'][0]['uri']
        def chunk(name, blob, pad):
            blob += pad * (-len(blob) % 4)
            return struct.pack('<I4s', len(blob), name) + blob
        chunks = chunk(b'JSON', json.dumps(self.doc).encode(), b' ') + chunk(b'BIN\0', self.data, b'\0')
        valid = struct.pack('<4sII', b'glTF', 2, 12 + len(chunks)) + chunks
        doc, blob = skin.parse(valid)
        self.assertEqual(skin.audit(doc, skin.buffers(doc, blob)), self.audit())
        for raw in [valid[:-1], valid[:8], valid+b'\0', valid[:16]+b'BIN\0'+valid[20:]]:
            with self.assertRaises(ValueError):
                skin.parse(raw)
        with self.assertRaises(ValueError):
            skin.buffers(doc, blob[:-1])

    def test_never_resolves_a_buffer_uri(self):
        self.doc['buffers'][0]['uri'] = 'unopened.bin'
        with self.assertRaisesRegex(ValueError, 'explicitly'):
            self.buf()
        self.assertTrue(skin.audit(self.doc, skin.buffers(self.doc, supplied=self.data))['pass'])
        with self.assertRaises(ValueError):
            skin.buffers(self.doc, supplied=self.data[:-1])

    def test_work_limit_and_invalid_empty(self):
        prim = self.doc['meshes'][0]['primitives'][0]
        with self.assertRaisesRegex(ValueError, 'split the asset'):
            skin.inspect_primitive(self.doc, [self.data], prim, 2, None, 23)
        self.doc['nodes'][2].pop('skin')
        with self.assertRaisesRegex(ValueError, 'no skinned'):
            self.audit()

    def test_cli_status_and_untouched_input(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / 'case.json'
            def run(tool, data, status, *args):
                path.write_bytes(data)
                proc = subprocess.run([sys.executable, '-B', '-I', '-S', tool.__file__, str(path), *args],
                                      cwd=tmp, text=True, capture_output=True, timeout=15)
                self.assertEqual(path.read_bytes(), data)
                self.assertEqual(proc.returncode, status, proc.stderr)
                self.assertNotIn('Traceback', proc.stderr)
                if status == 1:
                    self.assertFalse(json.loads(proc.stdout)['pass'])
                else:
                    self.assertEqual(proc.stdout, '')
            run(skin, strip.read_bytes(), 1, '--max-influences', '1')
            broken = json.loads(trace.read_text('utf8'))
            broken['probes'][0]['max_slide_mm'] = .5
            run(probe, json.dumps(broken).encode(), 1)
            for tool in [probe, skin, load('progression', 'design')]:
                run(tool, b'{"name":"one","name":"two"}', 2)
                run(tool, b'[]', 2)
