"""Python decision table and unit tests."""
from runtime import UI
from phase import launch, require, token, csv_file, checked

import json


def generate(ctx):
    repo = token(ctx.ask('Repository slug'))
    rows = ctx.rows('rule_id input_value expected_value','inputs/decisions.csv')
    rules = {key:result for rid,key,result in rows}
    require(len(rules)==len(rows) and len(set(r[0] for r in rows))==len(rows),
            'Each rule and input must be unique.')
    code = ('"""Draft string decision table. Unknown inputs raise KeyError."""\n'
            'RULES = ' + json.dumps(rules, indent=4) + '\n\n\ndef decide(value: str) -> str:\n    return RULES[value]\n')
    suite = ('import unittest\nfrom src.decisions import decide\n\n\nclass Rules(unittest.TestCase):\n'
             '    def test_cases(self):\n        for rule, value, expected in ' + repr(rows) + ':\n'
             '            with self.subTest(rule=rule):\n                self.assertEqual(decide(value), expected)\n\n'
             '    def test_unknown(self):\n        with self.assertRaises(KeyError):\n            decide("")\n')
    compile(code,'decisions.py','exec')
    compile(suite,'test_rules.py','exec')
    print('Syntax checked. After review run python -m unittest discover -s tests in the generated repository.')
    base = 'code/'+repo+'/'
    return {base+'src/decisions.py':code,base+'tests/test_rules.py':suite,
            base+'README.md':'# Decision table\n\nReview the supplied rules. Run python -m unittest discover -s tests from here.\n'}


if __name__ == '__main__':
    launch(__file__, 'Python decision table and unit tests', generate)
