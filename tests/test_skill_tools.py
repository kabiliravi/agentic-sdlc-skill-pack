import contextlib
import io
import os
import subprocess
import sys
import tempfile
import unittest
import zipfile
from pathlib import Path
from unittest.mock import patch

BASE = Path(__file__).resolve().parents[1]
SKILLS = BASE / '.agents/skills'
sys.path[:0] = [str(SKILLS / s / 'scripts') for s in ('interactive-cli-skill-creator', 'skill-plugin-release')]
import create
import release
import install
import ui


class TestTools(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name).resolve()
        subprocess.run(['git', 'init', '-q', str(self.root)], check=True)
        self.args = self.root, 'test-cli', 'Check Git', ['git'], 'skills/team'
        self.leaf = create.create(*self.args, apply=True)

    def test_portable_runtime(self):
        import shutil
        common = self.leaf.parents[1]/'common'
        detached = self.root/'export'/'test-cli'
        shutil.copytree(self.leaf, detached)
        for name, source in create.runtime_files().items():
            shared = common/('skill_ui.py' if name == 'ui.py' else name)
            self.assertEqual(source.read_text('utf8'), shared.read_text('utf8'))
            self.assertEqual(source.read_bytes(), (detached/'scripts'/name).read_bytes())
        for leaf in (self.leaf, detached):
            result = subprocess.run([sys.executable, '-I', '-B', '-m', 'unittest', 'discover', '-s', 'scripts'],
                                    cwd=leaf, capture_output=True, text=True, timeout=25)
            self.assertEqual(result.returncode, 0, result.stderr)
            self.assertIn('Ran 2 tests', result.stderr)
            session = subprocess.run([sys.executable, '-B', 'scripts/cli.py'], cwd=leaf,
                env=dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root), PATH='',
                         TEMP=str(self.root), TMP=str(self.root), TMPDIR=str(self.root)),
                input='L\nG\nR\nB\nI\n1\nL\nX\n', text=True, capture_output=True, timeout=15)
            self.assertEqual(session.returncode, 0, session.stderr)
            self.assertEqual(session.stdout.count('git | missing'), 2)

    def test_generated_docker_prompt(self):
        leaf = create.create(self.root, 'build-tools', 'Check Docker', ['docker'], 'skills/tools', True)
        result = subprocess.run([sys.executable, '-B', str(leaf/'scripts/cli.py')],
                                env=dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root), PATH=''),
                                input='L\nH\nD\nX\n', text=True, capture_output=True, timeout=10, check=True)
        self.assertIn('Use D on the intended host', result.stdout)
        self.assertIn('Linux SSH | one connection', result.stdout)
        self.assertIn('Windows SSH | one connection', result.stdout)
        self.assertIn('AI help', result.stdout)
        self.assertEqual((leaf/'scripts/skill_ai.py').read_bytes(),
                         (leaf.parents[1]/'common/skill_ai.py').read_bytes())
        self.assertTrue((leaf/'scripts/target.py').is_file())
        self.assertTrue((leaf.parents[1]/'common/target.py').is_file())
        self.assertIn('docker-setup sibling unavailable', result.stdout)

    def test_framework_shortcuts(self):
        leaf = create.create(self.root, 'build-lab', 'Check tools', ['java', 'python3'], 'skills/lab', True)
        result = subprocess.run([sys.executable, '-B', str(leaf/'scripts/cli.py')],
                                input='X\n', capture_output=True, text=True, check=True)
        self.assertIn('[J] Set up java', result.stdout)
        self.assertIn('[Y] Set up python', result.stdout)

    def test_catalog(self):
        parent = self.root / 'skills'
        for path in ['start.sh', 'start.bat', 'start.ps1', 'common/skill_ui.py', 'common/skill_vault.py']:
            self.assertTrue((parent/path).is_file())
        create.create(self.root, 'another-cli', 'Check Git', ['git'], 'skills/other', True)
        self.assertEqual((parent/'common/skill_vault.py').read_bytes(),
                         (parent/'other/another-cli/scripts/skill_vault.py').read_bytes())
        cmd = [sys.executable, '-B', str(parent/'common/catalog.py')]
        result = subprocess.run(cmd, input='A\nX\n', capture_output=True, text=True,
                                timeout=10, check=True, env=dict(os.environ,
                                USERPROFILE=str(self.root), HOME=str(self.root)))
        self.assertIn('Opening another-cli', result.stdout)
        self.assertGreaterEqual(result.stdout.count('Skills / 2'), 2)
        self.assertIn('test-cli', result.stdout)
        (parent/'start.sh').write_text('local change')
        with self.assertRaises(ValueError):
            create.create(self.root, 'third', 'Check Git', ['git'], 'skills/team', True)
        self.assertEqual((parent/'start.sh').read_text(), 'local change')
        self.assertFalse((parent/'team/third').exists())

    def test_run(self):
        result = subprocess.run([sys.executable, '-B', str(self.leaf / 'scripts/cli.py')],
                                env=dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root)),
                                input='L\nH\nC\nP\nB\nX\n', text=True, capture_output=True, check=True)
        self.assertIn('Local host', result.stdout)
        self.assertIn('Check Git', result.stdout)
        self.assertIn('git ', result.stdout)
        self.assertNotIn('\033', result.stdout)
        with self.assertRaises(ValueError):
            create.create(*self.args, apply=True)
        with self.assertRaises(ValueError):
            create.create(self.root, 'unsafe', 'text', [], 'skills/../../outside', True)

    def test_category_and_discovery(self):
        java = create.create(self.root, "java", "Install Java", [], "auto", True)
        self.assertEqual(java.parent.name, "frameworks")
        self.assertIn("javac", (java / "scripts/preflight.py").read_text())
        db = create.create(self.root, "mysql-cluster", "Install MySQL", [], "auto", True)
        self.assertEqual(db.parent.name, "databases")
        result = subprocess.run([sys.executable, "-B", str(db / "scripts/cli.py")],
            env=dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root), PATH=""),
            input="L\nH\nP\nB\nX\n", text=True, capture_output=True, check=True)
        for word in ("mysqld", "missing on PATH", "quorum", "NDB", "InnoDB"):
            self.assertIn(word, result.stdout)
        with self.assertRaises(ValueError):
            create.create(self.root, "unknown", "Check tools", [], "auto")

    def test_view(self):
        with patch('pathlib.Path.home', return_value=self.root), patch('tempfile.tempdir', str(self.root)):
            app = ui.UI('test')
            with patch('ui.key', side_effect=['/', 'R', '/', 'C', 'TAB', 'PGDN', 'LEFT', 'D', 'Q']), \
                    patch('builtins.input', side_effect=['[', 'start']), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                ui.view_logs([app.slug], ui.key)
            self.assertIn('Invalid regex', out.getvalue())
            self.assertTrue(app.log.exists())
            self.assertRaises(ValueError, app.ask, 'secret', 'saved', secret=True)

    def test_release(self):
        (self.leaf / 'test.log').write_text('excluded')
        (self.leaf / '.env').write_text('excluded')
        args = self.root, 'test-pack', '1.0.0'
        archive = release.build(*args, apply=True)
        with self.assertRaises(FileExistsError):
            release.build(*args, apply=True)
        with zipfile.ZipFile(archive) as z:
            self.assertFalse(any(x.endswith(('.env', '.log')) for x in z.namelist()))
            z.extractall(self.root / 'extracted')
        with patch.object(install, 'ROOT', self.root / 'extracted'):
            for target, folder in install.DEST.items():
                project = self.root / target
                project.mkdir()
                self.assertGreater(install.install(project, target), 0)
                self.assertFalse((project / folder).exists())
                install.install(project, target, True)
                self.assertEqual(install.install(project, target), 0)
                (project / folder / 'test-cli/SKILL.md').write_text('local edit')
                self.assertRaises(FileExistsError, install.install, project, target, True)
        create.create(self.root, 'another', 'Sample', [], 'skills', True)
        with self.assertRaises(ValueError):
            install.safe(self.root, '../escape')


if __name__ == '__main__':
    unittest.main()
