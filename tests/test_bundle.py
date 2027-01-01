"""Package integrity, reference coverage and publication boundaries."""
from collections import Counter, defaultdict, deque
import hashlib
import json
from pathlib import Path
import re
import unittest
from urllib.parse import unquote, urlsplit
from xml.etree import ElementTree

ROOT = Path(__file__).resolve().parents[1]
SK = ROOT / 'skills'
SKILLS = {p.name: p for p in SK.iterdir() if p.is_dir() and not p.name.startswith('.')}
ROLES = {'P':'game-director', 'D':'game-design', 'G':'game-design', 'A':'game-art', 'B':'game-business'}
EXPECTED = {'P':23,'D':31,'G':29,'A':52,'B':21}

# Only these reviewed exports may use map-specific formats. Keep all other
# PDFs, binary files and HTML outside the package.
MAP_DIR = 'assets/maps/1.4.0'
MAP_EXPORTS = {
    'game-craft.zh-CN.html': 'a5cfc46b86c1159d9039d76a53223bcf5f3bf933cfbd0e62d296f810a5737033',
    'game-craft.zh-CN.pdf': '63d6904c01e047fd5e35068202a9795949c3104a373420a4e5d0339c17657855',
    'game-craft.zh-CN.xmind': '6371f2aad7c801f487a1604d3b58431641141fde7bd07057886bc008c5ffa473',
    'overview.zh-CN.png': 'f30b79aedfd2a1e332d14f182aa9f45114b0bf30012309fec218d1a5a7554481',
}


def package_paths():
    # Ignore local version-control state, compiled Python caches and editor settings.
    omit = {'.git','__pycache__','.vscode','.idea'}
    todo = [ROOT]
    while todo:
        current = todo.pop()
        for p in current.iterdir():
            if p.name in omit:
                continue
            if p.is_dir() and not p.is_symlink():
                todo.append(p)
            else:
                yield p


FILES = set(package_paths())
NAMES = {p.relative_to(ROOT).as_posix() for p in FILES}
DOCS = {p: p.read_text(encoding='utf-8') for p in FILES if p.suffix == '.md'}
MANIFEST = json.loads((ROOT/'plugin.json').read_text(encoding='utf-8'))


def visible(text):
    fenced = False
    for n, line in enumerate(text.splitlines(), 1):
        if line.lstrip().startswith('```'):
            fenced = not fenced
        elif not fenced:
            yield n, line
    if fenced:
        raise ValueError('unterminated Markdown code fence')


def slug(title):
    clean = re.sub(r'[^\w\- ]','',title.lower())
    return clean.strip().replace(' ','-')


def anchors(text):
    found = set()
    for _, line in visible(text):
        m = re.match(r'^#{1,6}\s+(.+)',line)
        if m:
            root = slug(m.group(1))
            name, suffix = root, 0
            while name in found:
                suffix += 1
                name = f'{root}-{suffix}'
            found.add(name)
    return found


def links():
    for p, text in DOCS.items():
        for n, line in visible(text):
            for link in re.findall(r'\]\(([^)]+)\)',line):
                parsed = urlsplit(link)
                if parsed.scheme in {'https','mailto'}:
                    continue
                where = unquote(parsed.path)
                dest = (p.parent/where).resolve() if where else p
                yield p, n, link, dest, unquote(parsed.fragment)


LINKS = list(links())
EDGES = defaultdict(set)
for p, _, _, dest, _ in LINKS:
    EDGES[p].add(dest)


def reachable(start, within=None):
    seen, q = set(), deque([start])
    while q:
        p = q.popleft()
        if p in seen or (within and not p.is_relative_to(within)):
            continue
        seen.add(p)
        q.extend(EDGES[p])
    return seen


def scenario_rows():
    for line in DOCS[ROOT/'tests'/'scenarios.md'].splitlines():
        if re.match(r'^\| [PDGAB]\d\d \|',line):
            code, brief, target, markers, outcome = [c.strip() for c in line.strip('|').split('|')]
            ref = re.fullmatch(r'\[[^\]]+\]\(([^)]+)\)',target).group(1)
            yield code, brief, (ROOT/'tests'/ref).resolve(), re.findall(r'`([^`]+)`',markers), outcome


SCENARIOS = list(scenario_rows())


class Bundle(unittest.TestCase):
    def test_manifest(self):
        self.assertEqual(MANIFEST['name'],'game-craft')
        self.assertEqual(MANIFEST['displayName'],'Game Craft')
        self.assertEqual(MANIFEST['author']['name'],'E9C50')
        self.assertEqual(MANIFEST['repository'],'https://github.com/E9C50/game-craft')
        self.assertRegex(MANIFEST['version'],r'^\d+\.\d+\.\d+$')
        self.assertTrue(0 < len(MANIFEST['suggestedPrompts']) <= 3)
        self.assertLessEqual(len((ROOT/'plugin.json').read_bytes()),45*1024)
        self.assertEqual(set(SKILLS),set(ROLES.values()))

    def test_logo_has_no_external_dependencies(self):
        path = ROOT/MANIFEST['logo']
        self.assertIn(path,FILES)
        svg = ElementTree.fromstring(path.read_bytes())
        self.assertEqual(svg.get('viewBox'),'0 0 256 256')
        for element in svg.iter():
            self.assertIn(element.tag.split('}')[-1], {'svg','title','rect','path','g'})
            self.assertFalse(any('href' in name or name.startswith('on') for name in element.attrib))

    def test_frontmatter_and_dispatch_size(self):
        descriptions = set()
        for role, folder in SKILLS.items():
            body = DOCS[folder/'SKILL.md']
            header = re.match(r'\A---\nname: ([a-z0-9-]+)\ndescription: >-\n((?:  [^\n]+\n)+)---\n\n# ',body)
            self.assertIsNotNone(header, role)
            self.assertEqual(header.group(1), role)
            description=' '.join(header.group(2).split())
            self.assertTrue(60 <= len(description) <= 1024)
            self.assertNotIn(description, descriptions)
            descriptions.add(description)
            self.assertLessEqual(len(body.splitlines()), 200)
            self.assertIn(folder/'SOURCES.md',EDGES[folder/'SKILL.md'])
            self.assertLessEqual(sum(p.stat().st_size for p in FILES if p.is_relative_to(folder)), 6*1024**2)
        for path in FILES:
            if path.is_relative_to(SK):
                self.assertLessEqual(path.stat().st_size,45*1024,str(path))
                self.assertNotRegex(path.read_text(encoding='utf-8'),r'[\u4e00-\u9fff]')

    def test_local_links_case_and_anchors(self):
        for p, n, link, dest, fragment in LINKS:
            note = f'{p.name}:{n}: {link}'
            self.assertTrue(dest.is_relative_to(ROOT),note)
            self.assertIn(dest.relative_to(ROOT).as_posix(),NAMES,note)
            self.assertTrue(dest.is_file(),note)
            if fragment:
                self.assertIn(fragment,anchors(DOCS[dest]),note)

    def test_each_role_reaches_its_own_material(self):
        for role,base in SKILLS.items():
            expected = {p for p in FILES if p.is_relative_to(base)}
            visited = reachable(base/'SKILL.md',within=base)
            self.assertEqual(expected-visited,set(),role)

    def test_cross_role_routes(self):
        director = SK/'game-director'/'SKILL.md'
        self.assertTrue({d/'SKILL.md' for d in SKILLS.values() if d.name!='game-director'} <= EDGES[director])
        for base in SKILLS.values():
            route = reachable(base/'SKILL.md')
            self.assertIn(SK/'game-director'/'engine'/'engine-protocol.md',route)
            self.assertIn(SK/'game-business'/'checklists'/'monetization-ethics.md',route)

    def test_module_catalog(self):
        for role,n in [('game-design',15),('game-art',19),('game-business',10)]:
            base=SKILLS[role]
            refs = sorted((base/'references').glob('*.md'))
            self.assertEqual([p.name[:2] for p in refs],[f'{i:02d}' for i in range(1,n+1)])
            self.assertTrue(set(refs) <= EDGES[base/'SKILL.md'])
            for p in refs:
                self.assertRegex(DOCS[p],r'(?m)^## (Sources|Book context)\b',p.name)
                self.assertGreater(len(DOCS[p].split()),700,p.name)
        self.assertEqual(len(list((SK/'game-director'/'production').glob('*.md'))),5)
        self.assertEqual(len(list((SK/'game-director'/'protocol').glob('*.md'))),5)
        self.assertEqual(len(list(SK.glob('*/templates/*.md'))),33)
        self.assertEqual(len(list(SK.glob('*/checklists/*.md'))),6)
        self.assertEqual(len(list(SK.glob('*/examples/*.csv'))),5)
        self.assertEqual(len(list(SK.glob('*/examples/*.json'))),8)
        self.assertEqual(len(list(SK.glob('*/examples/*.gltf'))),2)
        for page in SK.glob('*/references/details/*.md'):
            self.assertRegex(DOCS[page],r'(?m)^## Sources\b',page.name)
        self.assertEqual(len(list(SK.glob('*/scripts/*.py'))),18)

    def test_advanced_workflows(self):
        modules = list(SK.glob('*/references/*.md')) + list(SK.glob('*/styles/*.md')) + list(SK.glob('*/production/*.md'))
        for path in modules:
            self.assertGreaterEqual(len(DOCS[path].split()), 3000, path.name)
        self.assertEqual({p.name for p in (ROOT/'tools').iterdir() if p.name!='__pycache__'},
                         {'install.py','releases.json'})

    def test_genre_and_style_routes(self):
        directory=SK/'game-design'/'genres'
        books=sorted(directory.glob('[0-9]*.md'))
        self.assertEqual([p.name[:2] for p in books],[f'{i:02d}' for i in range(1,30)])
        self.assertEqual({p for p in EDGES[directory/'_index.md'] if p.parent==directory},set(books))
        for p in books:
            self.assertIn(directory/'_index.md',EDGES[p])
            self.assertIn('premium',DOCS[p].casefold(),p.name)
            self.assertIn('f2p',DOCS[p].casefold(),p.name)
            self.assertRegex(DOCS[p],r'\d')
            self.assertGreaterEqual(len(DOCS[p].split()),1000,p.name)
        styles=SK/'game-art'/'styles'
        self.assertEqual({p.stem for p in styles.glob('*.md')},{'aaa-3d','pixel-2d','low-poly-3d','hd-2d'})
        self.assertTrue(set(styles.glob('*.md'))<=EDGES[styles.parent/'SKILL.md'])

    def test_lens_ids_and_unique_questions(self):
        text=DOCS[SK/'game-design'/'references'/'15-design-lenses.md']
        rows=re.findall(r'^- \*\*([A-Z]{2}\d+)\*\* (.+)',text,re.M)
        self.assertEqual(len(rows),107)
        self.assertEqual(len({k for k,_ in rows}),107)
        self.assertEqual(len({s.casefold() for _,s in rows}),107)
        counts=Counter(k[:2] for k,_ in rows)
        self.assertEqual(set(counts),set(re.findall(r'^### ([A-Z]{2}):',text,re.M)))
        self.assertEqual(len(counts),19)
        self.assertEqual({k for k,_ in rows},{f'{t}{i}' for t,n in counts.items() for i in range(1,n+1)})

    def test_source_maps(self):
        works = set()
        for letter,n in [('D',20),('A',20),('B',8),('P',3)]:
            s=DOCS[SK/ROLES[letter]/'SOURCES.md']
            rows=re.findall(r'^\| ([DPAB]\d{2}) \| ([^|]+) \|',s,re.M)
            self.assertEqual([x for x,_ in rows],[f'{letter}{i:02d}' for i in range(1,n+1)])
            works.update(title.strip() for _,title in rows)
        self.assertEqual(len(works),51)
        self.assertIn('Game Programming Patterns',DOCS[SK/'game-director'/'SOURCES.md'])

    def test_capability_map_links_and_coverage(self):
        directory = ROOT / MAP_DIR
        outline = directory / 'outline.zh-CN.md'
        maps = {directory / name for name in MAP_EXPORTS} | {outline}
        for readme in ('README.md', 'README.zh-CN.md'):
            self.assertTrue(maps <= EDGES[ROOT / readme])
        prefix = MANIFEST['repository'] + '/blob/c188719b3e4ef53ba37f50e2e5b7c36331cadbf1/'
        paths = re.findall(r'\]\(' + re.escape(prefix) + r'(skills/[^)]+)\)', DOCS[outline])
        self.assertEqual(len(paths), 174)
        self.assertEqual(len(set(paths)), len(paths))
        self.assertTrue(set(paths) <= NAMES)

    def test_no_unintended_material_or_private_paths(self):
        for p in FILES:
            rel=p.relative_to(ROOT)
            self.assertFalse(p.is_symlink(),str(rel))
            self.assertIn(rel.parts[0],{'skills','assets','tests','tools','plugin.json','README.md','README.zh-CN.md',
                                        '.gitignore','.gitattributes'},str(rel))
            if rel.parent.as_posix() == MAP_DIR and p.name in MAP_EXPORTS:
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(), MAP_EXPORTS[p.name], str(rel))
                continue
            self.assertTrue(p.suffix in {'.md','.py','.svg','.csv','.json'} or p.name in {'.gitignore','.gitattributes'}
                            or rel.as_posix() in {'skills/game-art/examples/strip.gltf',
                                                  'skills/game-art/examples/tile.gltf'}, str(rel))
            self.assertFalse({'notes','_extracted','node_modules'}.intersection(rel.parts),str(rel))
            if p.suffix=='.csv':
                self.assertTrue(rel.parts[:3] == ('skills','game-design','examples')
                                or rel.as_posix() == 'skills/game-business/examples/returns.csv')
            text=p.read_text(encoding='utf-8')
            self.assertTrue(text.strip(),str(rel))
            self.assertFalse(text.startswith('\ufeff'),str(rel))
            self.assertNotIn('\ufffd',text)
            if p.is_relative_to(SK) or p.name.startswith('README'):
                self.assertNotRegex(text,r'(?i)(?:[A-Z]:[\\/]Users[\\/]|/Users/[^/\s]+/|/home/[^/\s]+/|\.system_generated[/\\]|\b(?:TODO|FIXME|TBD)\b|distillation notes|\bnotes §\d)')
        ignore=(ROOT/'.gitignore').read_text(encoding='utf-8').splitlines()
        self.assertIn('/references/',ignore)
        self.assertNotIn('references/',ignore)

    def test_markdown_tables_and_fences(self):
        for p,s in DOCS.items():
            width=0
            previous=-1
            for n,line in visible(s):
                if not line.strip().startswith('|'):
                    width=0
                    continue
                self.assertTrue(line.endswith('|'),f'{p.name}:{n}')
                cols=len(re.split(r'(?<!\\)\|',line.strip()[1:-1]))
                if width and previous==n-1:
                    self.assertEqual(cols,width,f'{p.name}:{n}')
                else:
                    self.assertRegex(s.splitlines()[n],r'^\|[ :\-|]+\|$',f'{p.name}:{n}')
                    width=cols
                previous=n

    def test_bilingual_entry_points(self):
        for p,peer in [('README.md','README.zh-CN.md'),('README.zh-CN.md','README.md')]:
            body=DOCS[ROOT/p]
            self.assertIn(ROOT/peer,EDGES[ROOT/p])
            self.assertIn(MANIFEST['version'],body)
            for name in SKILLS:
                self.assertIn(SK/name/'SKILL.md',EDGES[ROOT/p])
            for term in ['29','107','Antigravity','Codex','Claude Code','DeepSeek Harness','tools/install.py','shot_audit.py',str(len(SCENARIOS)),'51','skin_audit.py','deformation_audit.py','progression.py','route_audit.py','motion_audit.py','demo_return.py','level_flow.py','balance.py','art_budget.py','decision_math.py',
                         'schedule.py','cohort_audit.py','combat_tune.py','reward_odds.py','skin_motion.py',
                         'material_audit.py','render_compare.py','Unreal','Unity','Godot','tests/verify.py','plugin validate']:
                self.assertIn(term,body,p)
            self.assertNotIn('v0.1',body)

    def test_scenario_distribution(self):
        self.assertEqual(Counter(k[0] for k,*_ in SCENARIOS),EXPECTED)
        self.assertEqual(len({row[0] for row in SCENARIOS}),sum(EXPECTED.values()))
        self.assertEqual(len({row[1] for row in SCENARIOS}),sum(EXPECTED.values()))
        targets={row[2] for row in SCENARIOS}
        self.assertTrue(set(SK.glob('*/references/*.md'))<=targets)
        self.assertTrue(set(SK.glob('game-design/genres/[0-9]*.md'))<=targets)
        self.assertTrue(set(SK.glob('game-art/styles/*.md'))<=targets)


class ScenarioCoverage(unittest.TestCase):
    """A static, role-scoped evidence check for every brief. No model output is graded."""


def scenario(code, brief, path, markers, criterion):
    def test(self):
        base=SK/ROLES[code[0]]
        self.assertIn(path,reachable(base/'SKILL.md',within=base))
        self.assertGreaterEqual(len(brief.split()),6)
        self.assertGreaterEqual(len(criterion.split()),10)
        self.assertEqual(len(set(markers)),2)
        for marker in markers:
            self.assertIn(marker.casefold(),DOCS[path].casefold(),f'{code}: missing {marker!r} in {path.name}')
    test.__doc__=brief
    return test


for row in SCENARIOS:
    setattr(ScenarioCoverage,'test_'+row[0],scenario(*row))
