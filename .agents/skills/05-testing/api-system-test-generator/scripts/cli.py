"""Python API status checks."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

import re


def generate(ctx):
    checks = ctx.rows('test_id path expected_status','inputs/api-tests.csv')
    require(len(set(v[0] for v in checks))==len(checks),'Duplicate test ID.')
    for name,path,status in checks:
        require(re.fullmatch(r'/[A-Za-z0-9_/-]*',path) and not path.startswith('//')
                and status.isdigit() and 100 <= int(status) <= 599,'Use relative API paths and HTTP status codes.')
    source = """import http.client
import os
import unittest
from urllib.parse import urlsplit

CHECKS = """ + repr(checks) + """


class StatusChecks(unittest.TestCase):
    def test_status(self):
        base = urlsplit(os.environ['TEST_BASE_URL'])
        self.assertTrue(base.scheme == 'https' and base.hostname and not base.username)
        for name, path, status in CHECKS:
            with self.subTest(test=name):
                conn = http.client.HTTPSConnection(base.hostname, base.port, timeout=15)
                try:
                    conn.request('GET', base.path.rstrip('/') + path)
                    self.assertEqual(conn.getresponse().status, int(status))
                finally:
                    conn.close()
"""
    compile(source,'test_api.py','exec')
    print(len(checks),'GET checks prepared. No HTTP requests sent.')
    return {'system-tests/python/test_api.py':source,
            'system-tests/python/README.md':'# Status checks\n\nReview target authorization and GET behavior. Set TEST_BASE_URL to the approved HTTPS test endpoint and run python -m unittest.\n'}


if __name__ == '__main__':
    launch(__file__, 'Python API status checks', generate)
