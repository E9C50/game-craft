"""Portable installation and local edit protection in disposable personal and project roots."""
import contextlib
import importlib.util
import io
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from test_bundle import ROOT

spec = importlib.util.spec_from_file_location('installer', ROOT/'tools'/'install.py')
host = importlib.util.module_from_spec(spec)
spec.loader.exec_module(host)


class Portable(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.home = Path(temp.name).resolve()
        self.root = self.home/'copies'

    def call(self, *args, expected=0):
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = host.main([str(a) for a in args])
        self.assertEqual(code, expected, err.getvalue())
        if code != 2:
            return json.loads(out.getvalue())
        self.assertTrue(err.getvalue())

    def paths(self, name, env=None, project=False):
        return host.destinations(name, project=self.home if project else None,
                                 home=self.home, env=env or {})

    def test_manifest(self):
        version, versions = host.manifest()
        self.assertIn('1.2.0', versions)
        self.assertIn('1.3.0', versions)
        self.assertIn(version, versions)
        self.assertEqual(len(versions[version]), 4)

    def test_personal_maps(self):
        shared = self.home/'.agents'/'skills'
        self.assertEqual(self.paths('all'), [shared, self.home/'.claude'/'skills'])
        self.assertEqual(self.paths('shared'), [shared])
        self.assertEqual(self.paths('codex'), [shared])
        self.assertEqual(self.paths('deepseek'), [self.home/'.dsh'/'skills'])
        self.assertEqual(self.paths('antigravity'), [self.home/'.gemini'/'config'/'skills'])

    def test_paths_can_be_customized(self):
        env = {'DSH_HOME': str(self.home/'dsh alt'), 'DSH_AGENTS_HOME': str(self.home/'a'),
               'CLAUDE_CONFIG_DIR': str(self.home/'claude alt')}
        self.assertEqual(self.paths('all',env), [self.home/n/'skills' for n in ('.agents','a','claude alt')])
        self.assertEqual(self.paths('deepseek',env), [self.home/'dsh alt'/'skills'])
        self.assertEqual(self.paths('claude',env), [self.home/'claude alt'/'skills'])
        self.assertEqual(self.paths('all',env,True), self.paths('all'))
        self.assertEqual(self.paths('antigravity',env,True), self.paths('shared'))
        with self.assertRaises(ValueError):
            self.paths('all', {'DSH_AGENTS_HOME':'relative'})

    def test_preview_apply_check_and_repeat(self):
        args = ['--dest', self.root]
        self.assertFalse(self.call(*args)['verified'])
        self.call(*args, '--check', expected=1)
        self.assertFalse(self.root.exists())
        self.assertTrue(self.call(*args, '--apply')['verified'])
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), sorted(host.SKILLS))
        self.assertTrue(self.call(*args, '--check')['verified'])
        m = self.root/'game-art'/'SKILL.md'
        time = m.stat().st_mtime_ns
        self.assertTrue(self.call(*args, '--apply')['verified'])
        self.assertEqual(m.stat().st_mtime_ns, time)

    def test_kit_for_all_project_hosts(self):
        project = self.home/'project with spaces'
        project.mkdir()
        result = self.call('--project', project, '--apply')
        self.assertEqual(len(result['paths']), 8)
        for folder in ('.agents', '.claude'):
            for name in host.SKILLS:
                p = project/folder/'skills'/name/'SKILL.md'
                self.assertEqual(p.read_bytes(), (ROOT/'skills'/name/'SKILL.md').read_bytes())
        self.assertFalse((project/'.gemini').exists())
        self.assertFalse((project/'.dsh').exists())

    def test_local_changes_and_unknown_files(self):
        self.call('--dest', self.root, '--apply')
        folder = self.root/'game-business'
        local = folder/'my own work.md'
        local.write_text('unpublished',encoding='utf8')
        (self.root/'game-art'/'SKILL.md').write_text('edited',encoding='utf8')
        result = self.call('--dest', self.root, '--apply', expected=1)
        self.assertFalse(result['verified'])
        self.assertEqual(sum(row['before']=='conflict' for row in result['paths']), 2)
        self.assertEqual(local.read_text(encoding='utf8'), 'unpublished')
        self.assertEqual((self.root/'game-art'/'SKILL.md').read_text(encoding='utf8'), 'edited')

    def test_other_skills_untouched(self):
        folder = self.root/'another-skill'
        folder.mkdir(parents=True)
        p = folder/'SKILL.md'
        p.write_text('kept', encoding='utf8')
        self.call('--dest', self.root, '--apply')
        self.assertEqual(p.read_text(encoding='utf8'), 'kept')

    def test_one_conflict_blocks_all_destinations(self):
        conflict = self.home/'.claude'/'skills'/'game-director'
        conflict.mkdir(parents=True)
        (conflict/'SKILL.md').write_text('mine', encoding='utf8')
        self.call('--project', self.home, '--apply', expected=1)
        self.assertFalse((self.home/'.agents').exists())
        self.assertEqual(list(conflict.parent.iterdir()), [conflict])

    def test_named_flat_file_blocks_install(self):
        self.root.mkdir()
        (self.root/'game-art.md').write_text('separate', encoding='utf8')
        self.call('--dest', self.root, '--apply', expected=2)
        self.assertFalse((self.root/'game-art').exists())

    def test_refuses_nested_or_invalid_roots(self):
        self.call('--project', self.root, expected=2)
        self.call('--dest', ROOT/'skills'/'game-art'/'test', expected=2)
        with self.assertRaises(ValueError):
            host.plan([self.root, self.root/'game-design'/'other'], *host.manifest())

    def test_previous_exact_copy_updates(self):
        old = self.root/'game-art'
        old.mkdir(parents=True)
        (old/'SKILL.md').write_text('synthetic old release',encoding='utf8')
        version, versions = host.manifest()
        versions['1.2.0']['game-art'] = host.fingerprint(old)
        changes = host.plan([self.root], version, versions)
        self.assertEqual(changes[0][3], 'update')
        host.install(changes)
        self.assertTrue(self.call('--dest', self.root, '--check')['verified'])

    def test_no_staging_files_on_success(self):
        self.root.mkdir()
        with patch.object(host, 'staging_directory', wraps=host.staging_directory) as stage:
            self.call('--dest', self.root, '--apply')
            self.call('--dest', self.root, '--apply')
        stage.assert_called_once_with(self.root)
        self.assertEqual(sorted(p.name for p in self.root.iterdir()), sorted(host.SKILLS))

    def test_invalid_source_stops_before_any_copy(self):
        actual = host.fingerprint

        def changed(path):
            if path == ROOT/'skills'/'game-director':
                return '0'*64
            return actual(path)

        with patch.object(host, 'fingerprint', changed):
            self.call('--dest', self.root, '--apply', expected=2)
        self.assertFalse(self.root.exists())

    def test_rollback_during_rename(self):
        old = self.root/'game-art'
        old.mkdir(parents=True)
        (old/'SKILL.md').write_text('previous',encoding='utf8')
        version, versions = host.manifest()
        versions['1.2.0']['game-art'] = host.fingerprint(old)
        changes = host.plan([self.root], version, versions)
        rename = Path.rename

        def fail_on_third(p, dest):
            if p.name == 'new-game-design':
                raise OSError('injected error')
            return rename(p, dest)

        with patch.object(Path, 'rename', fail_on_third), self.assertRaises(OSError):
            host.install(changes)
        self.assertEqual(list(self.root.iterdir()), [old])
        self.assertEqual((old/'SKILL.md').read_text(encoding='utf8'), 'previous')

    def test_late_edit_is_preserved(self):
        changes = host.plan([self.root], *host.manifest())
        mine = self.root/'game-business'
        mine.mkdir(parents=True)
        with self.assertRaises(ValueError):
            host.install(changes)
        self.assertEqual(list(self.root.iterdir()), [mine])
