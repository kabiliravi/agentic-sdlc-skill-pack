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

    def test_run(self):
        result = subprocess.run([sys.executable, '-B', str(self.leaf / 'scripts/cli.py')],
                                env=dict(os.environ, HOME=str(self.root), USERPROFILE=str(self.root)),
                                input='H\nC\nP\nB\nX\n', text=True, capture_output=True, check=True)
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
            input="H\nP\nB\nX\n", text=True, capture_output=True, check=True)
        for word in ("mysqld", "missing on PATH", "quorum", "NDB", "InnoDB"):
            self.assertIn(word, result.stdout)
        with self.assertRaises(ValueError):
            create.create(self.root, "unknown", "Check tools", [], "auto")

    def test_view(self):
        with patch('pathlib.Path.home', return_value=self.root), patch('tempfile.tempdir', str(self.root)):
            app = ui.UI('test')
            with patch('ui.key', side_effect=['/', 'R', '/', 'C', 'TAB', 'PGDN', 'LEFT', 'D']), \
                    patch('builtins.input', side_effect=['[', 'start', 'DELETE']), \
                    contextlib.redirect_stdout(io.StringIO()) as out:
                app.viewer()
            self.assertIn('Invalid regex', out.getvalue())
            self.assertFalse(app.log.exists())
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
