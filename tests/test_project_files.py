"""Run the project-file workflows as independent local commands, including negative decisions."""
import base64
import csv
import io
import json
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

from test_bundle import SK


def example(name):
    path, = SK.glob('*/examples/'+name)
    return path


def tool(name):
    path, = SK.glob('*/scripts/'+name+'.py')
    return path


class ProjectFiles(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory(prefix='Game Craft ')
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)

    def run_tool(self, name, args, code=0, as_json=True):
        f = tool(name)
        command = [sys.executable, '-I', '-S', '-B', '-X', 'utf8', str(f), *map(str, args)]
        used = {p: p.read_bytes() for p in args if isinstance(p, Path) and p.is_file()}
        result = subprocess.run(command, cwd=self.root, timeout=30, capture_output=True, encoding='utf8')
        self.assertEqual(result.returncode, code, result.stderr)
        self.assertNotIn('Traceback', result.stderr)
        for path, original in used.items():
            self.assertEqual(path.read_bytes(), original)
        if code == 2:
            self.assertTrue(result.stderr)
            self.assertFalse(result.stdout)
            return
        self.assertFalse(result.stderr)
        return json.loads(result.stdout) if as_json else result.stdout

    def edited(self, file, edit):
        payload = json.loads(example(file).read_text(encoding='utf8'))
        edit(payload)
        target = self.root / ('copy '+file)
        target.write_text(json.dumps(payload, allow_nan=False), encoding='utf8')
        return target

    def test_one_release_choice_with_independent_controls(self):
        scope = self.run_tool('schedule', [example('stations.json')])
        self.assertEqual([k for k, v in scope['options'].items()
                          if v['conservative']['scheduled_by_deadline']], ['stations-2'])
        render = self.run_tool('render_compare', [example('reflection.json')])
        self.assertEqual(render['eligible'], ['local_reflection'])
        tile = self.run_tool('material_audit', [example('tile.gltf'), '--mips'])
        self.assertEqual(tile['estimate']['known_image_bytes'], 340)
        bend = self.run_tool('skin_motion', [example('strip.gltf'), '--keep', 1, '--hz', 60, '--max-mm', 15], 1)
        self.assertEqual(bend['first_over_limit']['vertex'], 2)
        self.assertAlmostEqual(bend['first_over_limit']['seconds'], 14/60)
        control = self.run_tool('skin_motion', [example('strip.gltf'), '--keep', 2, '--max-mm', 0])
        self.assertEqual(control['peak_mm'], 0)
        self.assertEqual(list(self.root.iterdir()), [])

    def test_insufficient_evidence_never_qualifies_a_variant(self):
        def remove_cold(doc):
            doc['variants'][1]['runs'].pop()
        path = self.edited('reflection.json', remove_cold)
        result = self.run_tool('render_compare', [path], 1)
        self.assertEqual(result['variants']['local_reflection']['status'], 'unverified')
        self.assertEqual(result['eligible'], [])

    def test_external_size_unknown_failure_and_explicit_resolution(self):
        def external(doc):
            doc['images'][0] = {'uri': 'missing.png'}
        p = self.edited('tile.gltf', external)
        args = [p, '--max-mib', 1]
        self.assertIsNone(self.run_tool('material_audit', args, 1)['pass'])
        self.assertTrue(self.run_tool('material_audit', [*args, '--size', '0=8x4'])['pass'])
        self.assertFalse(self.run_tool('material_audit', [*args, '--size', '0=1024x512'], 1)['pass'])
        self.run_tool('material_audit', [*args, '--size', '0=8x4', '--size', '0=8x4'], 2)

    def test_glb_and_explicit_buffer_produce_same_measurement(self):
        doc = json.loads(example('strip.gltf').read_text(encoding='utf8'))
        data = base64.b64decode(doc['buffers'][0].pop('uri').split(',')[1])
        def chunk(tag, payload, pad):
            payload += pad * (-len(payload) % 4)
            return struct.pack('<I4s', len(payload), tag)+payload
        chunks = chunk(b'JSON', json.dumps(doc).encode(), b' ') + chunk(b'BIN\0', data, b'\0')
        a, b, c = [self.root/name for name in ['sample.glb', 'external.gltf', 'geometry.bin']]
        a.write_bytes(struct.pack('<4sII', b'glTF', 2, len(chunks)+12)+chunks)
        c.write_bytes(data)
        doc['buffers'][0]['uri'] = c.name
        b.write_text(json.dumps(doc), encoding='utf8')
        opts = ['--keep', 1, '--hz', 3]
        self.run_tool('skin_motion', [b, *opts], 2)
        attached = self.run_tool('skin_motion', [b, *opts, '--buffer', c])
        self.assertEqual(attached, self.run_tool('skin_motion', [a, *opts]))
        self.assertEqual(attached, self.run_tool('skin_motion', [example('strip.gltf'), *opts]))
        self.assertEqual(attached['samples'], 5)

    def test_protected_counter_and_reimport_of_a_local_alternative(self):
        # The first request links the armor counter. A later local-only option may be feasible.
        dest = self.root/'candidate.csv'
        base = example('combat.csv')
        args = [base, '--row', 'baseline', '--hits', '4', '--output', dest]
        block = self.run_tool('combat_tune', [*args, '--share', 'armored', '--protect', 'armored'], 1)
        self.assertFalse(block['written'])
        self.assertFalse(dest.exists())
        result = self.run_tool('combat_tune', args)
        self.assertTrue(result['written'])
        def forward(path):
            data = self.run_tool('balance', ['combat', path], as_json=False)
            return {r['id']: r for r in csv.DictReader(io.StringIO(data))}
        old, new = forward(base), forward(dest)
        self.assertEqual((old['baseline']['hits_to_kill'], new['baseline']['hits_to_kill']), ('5', '4'))
        self.assertEqual(new['baseline']['time_to_kill_s'], '1.7')
        self.assertEqual(old['armored'], new['armored'])
        self.assertEqual(old['small_buff'], new['small_buff'])
        self.run_tool('combat_tune', args, 2)

    def test_restored_guarantee_and_contested_pool(self):
        fresh = ['guarantee', '.1', '--guarantee-on', '10', '--per-session', '2']
        self.assertEqual(self.run_tool('reward_odds', fresh)['mean_new_sessions']['decimal'], '3.42800821')
        restored = self.run_tool('reward_odds', [*fresh, '--misses', 8])
        self.assertEqual(restored['mean_new_sessions']['exact'], '1')
        self.assertEqual(restored['remaining_attempt_limit'], 2)
        shop = ['pool', '--copies', 50, '--targets', 10, '--draws', 5]
        self.assertEqual(self.run_tool('reward_odds', [*shop, '--removed-targets', 5])['copies_remaining'], 45)
        self.run_tool('reward_odds', [*shop, '--removed-targets', 11], 2)

    def test_two_return_snapshots_and_clock_difference(self):
        def run(hour, *extra):
            args = [example('returns.csv'), '--lag-hours', 2, '--as-of', f'2026-01-10T{hour}:00:00Z', *extra]
            return self.run_tool('cohort_audit', args)
        noon, later = run(12), run(14)
        self.assertEqual(noon['arms']['A']['D1']['opened_rate'], noon['arms']['B']['D1']['opened_rate'])
        self.assertEqual([r['arms']['B']['D7']['played'] for r in (noon, later)], [0, 1])
        self.assertEqual(run(12, '--clock', 'utc')['arms']['A']['D1']['play_from_earlier_session'], 1)
        self.assertNotIn('"u1"', json.dumps(noon))

    def test_duplicate_keys_and_wrong_schemas_are_invalid(self):
        p = self.root/'data'
        p.write_bytes(b'{"name": 1, "name": 2}')
        for name in ['render_compare', 'material_audit', 'skin_motion', 'schedule']:
            self.run_tool(name, [p]+(['--keep', 2] if name == 'skin_motion' else []), 2)
        self.run_tool('cohort_audit', [example('combat.csv'), '--as-of', '2026-01-11T12:00:00Z'], 2)
        self.run_tool('combat_tune', [example('returns.csv'), '--row', 'u1', '--hits', 4], 2)
