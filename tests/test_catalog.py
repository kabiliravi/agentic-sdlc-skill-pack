"""Offline integration tests for the source tree, standalone skills and release."""
import contextlib
import io
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch
import xml.etree.ElementTree as ET
import zipfile

BASE = Path(__file__).resolve().parents[1]
ROOT = BASE/'.agents/skills'
LEAVES = {p.parent.name:p.parent for p in ROOT.rglob('SKILL.md')}
sys.path[:0] = [str(ROOT/'common'), str(ROOT/'skill-plugin-release/scripts')]
import catalog
import install
import release
import target


CASES = {
    'sdlc-master-orchestrator':([], 'input-manifest.csv'),
    'requirements-business-analysis':(['','functional','Review an order','spec ?2','high','owner','demo',''], 'requirements-register.csv'),
    'backlog-capability-epic-story':(['','Orders','Review','View details','REQ-0001','Show amount',''],'product-backlog.xlsx'),
    'feedback-issue-management':(['jira','Story','', 'STORY-0001','EPIC-0001','Order','REQ-0001','Review',''],'tracker-sync/jira-import.csv'),
    'roadmap-gantt-budget':(['2026-12-18','USD','','Test','Ops','2','400',''],'project-plan.xlsx'),
    'artifact-naming-standards':(['','orders','qa','api','logs','Ops',''],'naming-conventions.xlsx'),
    'architecture-detailed-design':(['','Shop & returns','Payments','HTTPS',''],'design/components.drawio'),
    'application-code-unit-tests':(['orders','','BR-0001','new','open',''],'code/orders/src/decisions.py'),
    'repo-topology-bootstrap':(['','orders','COMP-0001','Ops','private',''],'repositories.csv'),
    'api-system-test-generator':(['','TEST-0001','/health','200',''],'system-tests/python/test_api.py'),
    'cloud-iac-generator':(['aws','qa','us-east-1','5.0.0'],'iac/live/qa/main.tf.json'),
    'cicd-pipeline-generator':(['orders','jenkins','maven'],'pipelines/orders/Jenkinsfile'),
    'artifact-publisher':(['','inputs/spec.md','internal','restricted',''],'publication-manifest.csv')
}


class CatalogTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name).resolve()
        self.env = dict(os.environ, HOME=str(self.tmp), USERPROFILE=str(self.tmp),
                        TEMP=str(self.tmp), TMP=str(self.tmp), TMPDIR=str(self.tmp), PYTHONUTF8='1')
        self.env.pop('SKILL_JENKINS_HOST',None)

    def invoke(self, script, keys):
        answer = subprocess.run([sys.executable, '-B', str(script)], input='\n'.join(keys)+'\n',
                                capture_output=True, text=True, encoding='utf8', env=self.env,
                                cwd=self.tmp, timeout=15)
        self.assertEqual(answer.returncode,0,answer.stderr)
        self.assertNotIn('Traceback',answer.stderr)
        return answer.stdout

    def project(self, name):
        folder = self.tmp/name
        (folder/'inputs').mkdir(parents=True)
        (folder/'inputs/spec.md').write_text('Reviewed example')
        return folder

    def test_every_leaf(self):
        self.assertEqual(set(catalog.catalog()), set(LEAVES.values()))
        for slug,folder in LEAVES.items():
            with self.subTest(slug=slug):
                self.assertTrue(catalog.command(folder))
                for suffix in ('bat','ps1','sh'):
                    self.assertTrue((folder/('start.'+suffix)).is_file())
                for shared, leaf in [('skill_ai.py','skill_ai.py'),('skill_ui.py','ui.py'),('target.py','target.py'),
                                     ('phase.py','phase.py'),('workbook.py','workbook.py')]:
                    path = folder/'scripts'/leaf
                    if path.exists():
                        self.assertEqual(path.read_text('utf8'), (ROOT/'common'/shared).read_text('utf8'))
                keys = ['L'] if (folder/'scripts/phase.py').exists() else []
                out = self.invoke(folder/'scripts/cli.py', keys+['D','Z','X'])
                self.assertIn('READ ONLY',out)
                self.assertIn('Local host',out)

    def test_outputs(self):
        for slug,(values,rel) in CASES.items():
            with self.subTest(slug=slug):
                folder = self.project(slug)
                out = self.invoke(LEAVES[slug]/'scripts/cli.py',
                                  ['L','O',str(folder),'G',*values,'W','WRITE','T','X'])
                self.assertIn('outputs against',out,out[-1400:])
                path = folder/'outputs'/rel
                self.assertTrue(path.is_file())
                if path.suffix == '.xlsx':
                    with zipfile.ZipFile(path) as z:
                        self.assertIsNone(z.testzip())
                        for key in z.namelist():
                            ET.fromstring(z.read(key))
                        if slug=='roadmap-gantt-budget':
                            self.assertIn(b'2026-12-21',z.read('xl/worksheets/sheet1.xml'))
                            self.assertIn(b'<v>800.0</v>',z.read('xl/worksheets/sheet1.xml'))
                if path.suffix == '.drawio':
                    self.assertEqual(len(ET.parse(path).findall('.//mxCell[@edge="1"]')),1)
                if path.suffix == '.json':
                    json.loads(path.read_text())
                if path.suffix == '.py':
                    compile(path.read_text(),str(path),'exec')
                if slug=='application-code-unit-tests':
                    subprocess.run([sys.executable,'-B','-m','unittest','discover','-s','tests'],
                                   cwd=path.parents[1],check=True,capture_output=True,timeout=10)

    def test_cancel_conflict_and_tampering(self):
        project = self.project('example')
        script = LEAVES['sdlc-master-orchestrator']/'scripts/cli.py'
        prefix = ['L','O',str(project)]
        self.invoke(script,prefix+['G','W','','X'])
        self.assertFalse((project/'outputs').exists())
        self.invoke(script,prefix+['G','W','WRITE','X'])
        path = project/'outputs/input-manifest.csv'
        path.write_text('manual changes')
        out = self.invoke(script,prefix+['T','G','W','X'])
        self.assertIn('checksum mismatch',out)
        self.assertIn('Output exists',out)
        self.assertEqual(path.read_text(),'manual changes')

    def test_ssh_cancellation(self):
        with patch.object(target.shutil, 'which', return_value='ssh'), \
                patch('builtins.input',side_effect=['lab','22','operator','wrong-host']), \
                patch.object(target,'identify',return_value=('Linux','lab')), \
                patch.object(target,'transfer') as transfer, patch.object(target,'bootstrap') as bootstrap:
            target.remote(LEAVES['apache-php-cgi-setup'], '', mode='B')
            transfer.assert_not_called()
            bootstrap.assert_not_called()

    def test_companion_requires_review(self):
        folder = self.tmp/'pack/.agents/skills/tools/demo'
        root = self.tmp/'agentic-devops/.agents/skills'
        path = root/'frameworks/java/scripts/cli.py'
        path.parent.mkdir(parents=True)
        path.touch()
        with patch('builtins.input',side_effect=['','TRUST']):
            self.assertIsNone(target.setup_root(folder,'java'))
            self.assertEqual(target.setup_root(folder,'java'),root)

    def test_bulk_and_traversal(self):
        project = self.project('bulk')
        data = project/'inputs/requirements.csv'
        data.write_text('type,statement,source,priority,owner,acceptance_method\n'
                        'functional,=sample,spec,high,team,demo\n'
                        'functional,Test,spec,high,team,test\n')
        script = LEAVES['requirements-business-analysis']/'scripts/cli.py'
        prefix = ['L','O',str(project),'G']
        self.invoke(script,prefix+['../outside.csv','X'])
        self.assertFalse((project/'outputs').exists())
        self.invoke(script,prefix+['','W','WRITE','X'])
        result = (project/'outputs/requirements-register.csv').read_text()
        self.assertIn('REQ-0002',result)
        self.assertIn("'=sample",result)

    def test_standalone_and_ssh_files(self):
        for slug in [*CASES,'apache-php-cgi-setup']:
            with zipfile.ZipFile(io.BytesIO(target.bundle(LEAVES[slug]))) as archive:
                self.assertIn('SKILL.md',archive.namelist())
                if slug=='apache-php-cgi-setup':
                    self.assertIn('templates/php-cgi.conf',archive.namelist())
                    self.assertIn('scripts/install-php-cgi.sh',archive.namelist())
                self.assertFalse(any(n.startswith(('config/','outputs/')) for n in archive.namelist()))
        folder = self.tmp/'standalone'
        shutil.copytree(LEAVES['roadmap-gantt-budget'],folder)
        self.assertIn('schedule', self.invoke(folder/'scripts/cli.py',['L','X']))

    def test_resume_project_after_exit(self):
        slug = 'requirements-business-analysis'
        script = LEAVES[slug]/'scripts/cli.py'
        project = self.project(slug)
        self.invoke(script, ['L','O',str(project),'G'])
        out = self.invoke(script, ['R','X'])
        self.assertIn('Resume G', out)
        self.assertIn(str(project), out)
        self.invoke(script, ['L','F','X'])
        self.assertNotIn('Resume G', self.invoke(script, ['L','X']))

    def test_parent_returns(self):
        out = self.invoke(ROOT/'common/catalog.py',['A','A','L','X','X','X'])
        self.assertEqual(out.count('CLI    sdlc-master-orchestrator'),2)
        self.assertIn('Back to skills',out)

    def test_devops_return(self):
        target = self.tmp/'devops'
        script = target/'.agents/skills/common/catalog.py'
        script.parent.mkdir(parents=True)
        script.write_text("print('DevOps reached')")
        self.env['AGENTIC_DEVOPS_ROOT'] = str(target)
        out = self.invoke(ROOT/'common/catalog.py',['G','D','X','X'])
        for number in range(8):
            self.assertIn(f'{number:02}-', out)
        self.assertIn('DevOps reached', out)
        self.assertEqual(out.count('Open agentic-devops catalog'), 2)
        for slug in ('apache-php-cgi-setup','cicd-pipeline-generator','cloud-iac-generator'):
            self.assertIn('DevOps reached', self.invoke(LEAVES[slug]/'scripts/cli.py',['L','B','X']))
        self.env['AGENTIC_DEVOPS_ROOT'] = str(BASE)
        self.assertIn('unavailable', self.invoke(ROOT/'common/catalog.py',['G','D','X','X']))

    def test_packaged_catalog(self):
        with contextlib.redirect_stdout(io.StringIO()):
            files,count = release.collect(BASE,'test-pack','1.2.3')
            extracted = self.tmp/'bundle'
            for name,content in files.items():
                dest = extracted/name
                dest.parent.mkdir(parents=True,exist_ok=True)
                dest.write_bytes(content)
            project = self.project('installed')
            with patch.object(install,'ROOT',extracted):
                install.install(project,'codex',True)
        root = project/'.agents/skills'
        self.assertEqual(count,len(LEAVES))
        self.assertTrue((root/'start.sh').exists())
        self.assertIn('Open agentic-devops catalog',self.invoke(root/'common/catalog.py',['G','X','X']))
        self.assertEqual(self.invoke(root/'common/catalog.py',['TAB']).split('Skills / ')[-1].count('CLI    '),count)
        self.assertIn('Preview',self.invoke(root/'requirements-business-analysis/scripts/cli.py',['L','X']))
