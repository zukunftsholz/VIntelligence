import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from tools import build_kit, spine_mcp, validate


ROOT = Path(__file__).resolve().parents[1]


class Framework(unittest.TestCase):
    def setUp(self):
        work = tempfile.TemporaryDirectory()
        self.addCleanup(work.cleanup)
        self.work = Path(work.name)

    def test_portable_guide(self):
        result = spine_mcp.call('spine_guide', {})['content'][0]['text']
        guide = ROOT / 'skills/brand-spine/SKILL.md'
        self.assertEqual(result, guide.read_text(encoding='utf-8'))
        self.assertEqual(subprocess.check_output(
            [sys.executable, '-B', '-X', 'utf8', str(ROOT / 'tools/spine.py')],
            cwd=self.work, encoding='utf-8').strip(), result.strip())

    def edition(self):
        src, dst = self.work / 'src', self.work / 'dst'
        src.mkdir()
        for name in build_kit.CORE:
            (src / name).write_bytes(name.encode('ascii'))
        return src, dst

    def test_copy_preserves_attachments_and_refuses_overwrite(self):
        src, dst = self.edition()
        (src / 'nested').mkdir()
        (src / 'nested/file.bin').write_bytes(bytes(range(256)))
        build_kit.package(src, dst)

        def contents(folder):
            return {p.relative_to(folder): p.read_bytes() for p in folder.rglob('*') if p.is_file()}

        self.assertEqual(contents(src), contents(dst))
        with self.assertRaises(ValueError):
            build_kit.package(src, dst)

    def test_private_files_and_incomplete_motion_never_ship(self):
        src, dst = self.edition()
        for name in ('HANDOFF.md', 'quarantined-ai-prose.md', '.notes'):
            with self.subTest(name=name):
                (src / name).touch()
                with self.assertRaises(ValueError):
                    build_kit.package(src, dst)
                self.assertFalse(dst.exists())
                (src / name).unlink()
        (src / 'motion-specimen.html').write_bytes(b'x')
        with self.assertRaises(ValueError):
            build_kit.package(src, dst, with_motion=True)
        (src / 'motion.tokens.css').write_bytes(b'x')
        with self.assertRaises(ValueError):
            build_kit.package(src, dst)
        build_kit.package(src, dst, with_motion=True)
        self.assertEqual((dst / 'motion.tokens.css').read_bytes(), b'x')

    def test_direct_evidence_without_culture_fields(self):
        data = json.loads((ROOT / 'templates/brand.json').read_text(encoding='utf-8'))
        data.pop('intent', None)
        data.pop('principles', None)
        data['meta']['steward'] = 'unit-test'
        for domain in ('LOGO', 'COL', 'TYP', 'VOI'):
            data['identity'][domain] = [dict(id=domain + '-01', tier='invariant',
                                             rule='Retain original', test='Compare to source', source='A1')]
        data['assets']['contrast_pairs'] = [dict(fg='#000000', bg='#ffffff')]
        data['governance'] = dict(assets_license=dict(marks='restricted', content='CC0',
                                                       fonts='OFL-1.1', code_tokens='MIT'),
                                  trademark='restricted', accessibility_floor='WCAG 2.2 AA')
        path = self.work / 'index.json'

        def check(*args, expected=0):
            path.write_text(json.dumps(data), encoding='utf-8')
            cmd = [sys.executable, '-B', '-X', 'utf8', *args, str(path)]
            if args[0] == 'tools/validate.py':
                cmd.append('--strict')
            result = subprocess.run(cmd, cwd=ROOT, capture_output=True, encoding='utf-8')
            self.assertEqual(result.returncode, expected, result.stdout + result.stderr)
            return result.stdout

        check('tools/validate.py')
        check('tools/triage.py', 'gate')
        rule = data['identity']['LOGO'][0]
        rule['why'] = ['P404']
        self.assertIn('P404', check('tools/validate.py', expected=1))
        del rule['why'], rule['source']
        self.assertIn(rule['id'], check('tools/validate.py', expected=1))

    def test_contrast_thresholds(self):
        self.assertEqual(validate.contrast_ratio('#000000', '#FFFFFF'), 21)
        pairs = [dict(fg=fg, bg='#FFFFFF') for fg in ('#767676', '#777777')]
        grades = [row[-1] for row in validate.contrast_matrix({'assets': {'contrast_pairs': pairs}})]
        self.assertEqual(grades, ['PASS AA', 'FAIL'])
