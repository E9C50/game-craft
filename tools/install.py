"""Preview, install or verify the same Game Craft skills on local hosts. Python 3.10+."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import stat
import sys
import tempfile
import uuid

ROOT = Path(__file__).resolve().parents[1]
SKILLS = ('game-art', 'game-business', 'game-design', 'game-director')
TARGETS = ('all', 'shared', 'codex', 'claude', 'deepseek', 'antigravity')


def require(condition, reason):
    if not condition:
        raise ValueError(reason)


def direct(p):
    """Never follow links or Windows junctions below an installation root."""
    try:
        info = p.lstat()
    except FileNotFoundError:
        return False
    require(not stat.S_ISLNK(info.st_mode) and
            not getattr(info, 'st_file_attributes', 0) & stat.FILE_ATTRIBUTE_REPARSE_POINT,
            f'link or junction, inspect manually: {p}')
    require(stat.S_ISREG(info.st_mode) or stat.S_ISDIR(info.st_mode), f'unsupported entry: {p}')
    return True


def absolute(path):
    p = Path(os.path.abspath(Path(path).expanduser()))
    require(p != p.parent, 'choose a skills directory below the filesystem root')
    for base in [*reversed(p.parents), p]:
        if direct(base):
            require(base.is_dir(), f'expected a directory: {base}')
    return p


def destinations(target='all', project=None, dest=None, home=None, env=None):
    if dest is not None:
        return [absolute(dest)]
    personal = project is None
    base = absolute(Path.home() if home is None else home) if personal else absolute(project)
    require(base.is_dir(), f'create or choose an existing project or home: {base}')
    env = os.environ if env is None else env

    def config(key, default):
        val = env.get(key, '') if personal else ''
        if val:
            require(Path(val).expanduser().is_absolute(), f'{key} must use an absolute path')
            return Path(val).expanduser()
        return base / default

    shared = base / '.agents' / 'skills'
    if target in ('shared', 'codex'):
        dirs = [shared]
    elif target == 'antigravity':
        dirs = [base / '.gemini' / 'config' / 'skills' if personal else shared]
    elif target == 'deepseek':
        dirs = [config('DSH_HOME', '.dsh') / 'skills']
    elif target == 'claude':
        dirs = [config('CLAUDE_CONFIG_DIR', '.claude') / 'skills']
    elif target == 'all':
        dirs = [shared, config('DSH_AGENTS_HOME', '.agents') / 'skills',
                config('CLAUDE_CONFIG_DIR', '.claude') / 'skills']
    else:
        raise ValueError('unknown target')
    return list(dict.fromkeys(absolute(p) for p in dirs))


def fingerprint(folder):
    """Compare the complete named folder, including extra files and empty directories."""
    if not direct(folder):
        return None
    require(folder.is_dir(), f'expected a skill directory: {folder}')
    pending = [folder]
    entries = {}
    while pending:
        base = pending.pop()
        for p in base.iterdir():
            require(direct(p), f'entry changed while reading: {p}')
            key = p.relative_to(folder).as_posix()
            require(len(entries) < 4096 and p.stat().st_size <= 16*1024*1024,
                    f'large or unrelated folder, inspect manually: {folder}')
            if p.is_dir():
                entries[key+'/'] = ''
                pending.append(p)
            else:
                entries[key] = hashlib.sha256(p.read_bytes()).hexdigest()
    return hashlib.sha256(json.dumps(entries, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def manifest():
    version = json.loads((ROOT/'plugin.json').read_text(encoding='utf-8'))['version']
    versions = json.loads((ROOT/'tools'/'releases.json').read_text(encoding='utf-8'))
    require(version in versions, 'package version missing in releases.json')
    require(all(set(v) == set(SKILLS) for v in versions.values()), 'invalid skill inventory')
    for name in SKILLS:
        source = ROOT/'skills'/name
        require(fingerprint(source) == versions[version][name],
                f'source differs from release, use a clean copy: {name}')
    return version, versions


def plan(roots, version, versions):
    result = []
    for root in roots:
        require(not root.is_relative_to(ROOT/'skills'), 'destination inside the packaged skills')
        for name in SKILLS:
            path = root / name
            require(not ROOT.is_relative_to(path), 'source inside destination')
            for other in roots:
                require(not other.is_relative_to(path), 'overlapping skill roots')
            require(not direct(root / (name+'.md')), f'flat skill with same name: {root / (name+".md")}')
            before = fingerprint(path)
            if before is None:
                status = 'install'
            elif before == versions[version][name]:
                status = 'current'
            elif any(before == data[name] for key, data in versions.items() if key != version):
                status = 'update'
            else:
                status = 'conflict'
            result.append((path, before, versions[version][name], status))
    return result


def staging_directory(root):
    # On Windows a private temporary directory can give every descendant the
    # staging account's ACL. A rename on the same volume then preserves it.
    # Create an ordinary directory under the intended root to inherit its ACL.
    if os.name == 'nt':
        folder = root / ('.game-craft-' + uuid.uuid4().hex)
        folder.mkdir()
        return folder
    return Path(tempfile.mkdtemp(prefix='.game-craft-', dir=root))


def install(changes):
    """Stage exact copies on each destination volume, then swap only known skill folders."""
    import shutil
    require(not any(item[3] == 'conflict' for item in changes), 'local differences, nothing installed')
    work = [item for item in changes if item[3] != 'current']
    temps = {}
    moved = []
    preserve = set()
    try:
        for path, before, after, status in work:
            root = absolute(path.parent)
            root.mkdir(parents=True, exist_ok=True)
            if root not in temps:
                temps[root] = staging_directory(root)
            new = temps[root]/('new-'+path.name)
            shutil.copytree(ROOT/'skills'/path.name, new, symlinks=True)
            require(fingerprint(new) == after, f'staged copy differs: {path}')
        for path, before, after, status in work:
            folder = temps[absolute(path.parent)]
            new, old = folder/('new-'+path.name), folder/('old-'+path.name)
            require(fingerprint(path) == before, f'changed since preview: {path}')
            if before is not None:
                path.rename(old)
            moved.append((path, before, after, old))
            require(not direct(path), f'destination appeared during install: {path}')
            new.rename(path)
        for path, before, after, _ in changes:
            require(fingerprint(path) == after, f'verification failed: {path}')
        for path, before, after, old in moved:
            require(fingerprint(old) == before, f'previous files changed during update: {path}')
    except BaseException:
        for path, before, after, old in reversed(moved):
            try:
                if direct(path):
                    require(fingerprint(path) == after, f'changed during recovery: {path}')
                    path.rename(old.parent/('recover-'+path.name))
                if before is not None:
                    old.rename(path)
            except (OSError, ValueError) as exc:
                preserve.add(old.parent)
                print(f'Inspect {path} and preserved backup {old.parent}: {exc}', file=sys.stderr)
        raise
    finally:
        for folder in temps.values():
            if folder not in preserve:
                shutil.rmtree(folder)


def main(argv=None):
    cli = argparse.ArgumentParser(description=__doc__)
    group = cli.add_mutually_exclusive_group()
    group.add_argument('--target', choices=TARGETS, default='all',
                       help='all uses shared discovery plus Claude Code (default)')
    group.add_argument('--dest', type=Path, help='explicit skills directory, e.g. a test location')
    cli.add_argument('--project', type=Path, help='existing project root, otherwise personal')
    mode = cli.add_mutually_exclusive_group()
    mode.add_argument('--apply', action='store_true', help='install after a clean preflight')
    mode.add_argument('--check', action='store_true', help='return 1 if any selected copy differs')
    args = cli.parse_args(argv)
    if args.dest and args.project:
        cli.error('choose --dest or --project')
    try:
        version, versions = manifest()
        roots = destinations(args.target, args.project, args.dest)
        changes = plan(roots, version, versions)
        conflict = any(row[3] == 'conflict' for row in changes)
        pending = any(row[3] != 'current' for row in changes)
        if args.apply and not conflict:
            install(changes)
        result = {'version': version, 'mode': 'apply' if args.apply else 'check' if args.check else 'preview',
                  'paths': [{'path': str(path), 'before': status} for path, _, _, status in changes],
                  'verified': not pending or bool(args.apply and not conflict)}
        print(json.dumps(result, indent=2))
        if conflict:
            print('Local differences. Nothing installed. Compare manually or choose another root.', file=sys.stderr)
        return int(conflict or (args.check and pending))
    except (KeyError, OSError, TypeError, ValueError) as exc:
        print(f'Cannot complete installation: {exc}', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
