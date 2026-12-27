"""Offline integration checks for guided and direct planning."""
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from product_plan import compare, preset, allowed, estimate, backlog, export, validate


class PlannerTests(unittest.TestCase):
    def test_presets(self):
        p = preset()
        self.assertEqual(estimate(p)[1], 0)
        self.assertNotIn('Jira Cloud', allowed(p, 'Issue tracking'))
        self.assertNotIn('AWS Lambda', allowed(p, 'Production'))
        p['stack']['Feature tracking'] = 'None'
        self.assertEqual(len(backlog(p, 'Feature', 'Bug')), 1)
        p['stack']['Source control'] = 'GitHub Team'
        p['stack']['AI assistant'] = 'GitHub Copilot Pro'
        p['numbers'].update({'Seats':3,'Actions minutes':4000,'Build hours':100,'Hourly USD':50})
        self.assertEqual(estimate(p)[1:], (48,5144))

    def test_shared_seats_and_distinct_environments(self):
        p = preset()
        p['mode'] = 'Custom stack'
        p['stack'].update({'Planning':'Jira Cloud','Feature tracking':'Jira Cloud','Issue tracking':'Jira Cloud',
                           'Development':'Local hardware','QA hosting':'GCP Cloud Run','Production':'GCP Cloud Run',
                           'Functional QA':'BrowserStack','Performance QA':'Grafana Cloud k6','Domain':'Cloudflare Registrar'})
        p['rates']['Jira Cloud'] = 8
        self.assertEqual(estimate(p)[1],154)
        self.assertIn('AWS Lambda', compare(p))
        p['mode'] = 'GitHub only'
        with self.assertRaises(ValueError):
            validate(p)

    def test_export_guard(self):
        with tempfile.TemporaryDirectory() as d:
            p = preset()
            export(d,p,'brief',[])
            with self.assertRaises(FileExistsError):
                export(d,p,'overwrite',[])
            with self.assertRaises(ValueError):
                export(d,dict(p,product='../outside'),'bad',[])
            with self.assertRaises(ValueError):
                backlog(p,'=invalid','')

    def test_wizard(self):
        with tempfile.TemporaryDirectory() as d:
            env = dict(os.environ,USERPROFILE=d, HOME=d, PYTHONUTF8='1')
            commands = ['W','E','','example-owner','','A private MVP','.','E','A','A','E','A','A',
                        'E','Build a page','.','Check rendering','.','E','N','E','WRITE',d,'X']
            subprocess.run([sys.executable,'-B',str(Path(__file__).with_name('cli.py'))],
                           env=env,input='\n'.join(commands)+'\n',capture_output=True,text=True,check=True,timeout=15)
            dest = Path(d)/'agentic-website-builder'
            self.assertEqual(len(list((dest/'inputs').glob('*.md'))),2)
            self.assertIn('GitHub Projects',(dest/'providers.csv').read_text())
            bundle = json.loads((dest/'product.json').read_text())
            self.assertEqual([i['kind'] for i in bundle['items']], ['feature','issue'])
            self.assertEqual(bundle['plan']['owner'],'example-owner')
            self.assertNotIn('A private MVP',str(bundle))
            self.assertIn('A private MVP',(dest/'MVP.md').read_text())
            for state in Path(d).rglob('defaults.json'):
                self.assertNotIn('Check rendering',state.read_text())


if __name__ == '__main__':
    unittest.main()
