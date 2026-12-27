"""Build deterministic plans without executing user content or contacting a provider."""
import csv
import io
import json
import math
import re
from pathlib import Path
from stack_catalog import OPTIONS, TOOLS

LICENSES = ['Undecided', 'Proprietary EULA', 'MIT', 'Apache-2.0', 'GPL-3.0', 'LGPL-3.0', 'MPL-2.0', 'BSD-3-Clause', 'AGPL-3.0', 'Custom']
NUMBERS = {'Seats': 1, 'Months': 3, 'Actions minutes': 1000, 'Extra monthly USD': 0,
           'One-time USD': 0, 'Build hours': 0, 'Hourly USD': 0, 'Monthly budget USD': 50}
PATTERN = r'[a-z0-9]+(?:-[a-z0-9]+)*'


def preset(slug='agentic-website-builder'):
    if not re.fullmatch(PATTERN, slug) or len(slug) > 70:
        raise ValueError('Choose a lowercase product slug with hyphens, up to 70 characters.')
    return dict(product=slug, owner='', project=slug+' MVP 1', visibility='private',
                license='Undecided', mode='GitHub only', rates={}, numbers=NUMBERS.copy(),
                stack={key: options[0] for key, options in OPTIONS.items()})


def allowed(p, key):
    choices = OPTIONS[key]
    if p['mode'] == 'Custom stack':
        return choices
    return [v for v in choices if v.startswith('GitHub') or v == 'None'
            or key in ('UI', 'Backend') or v in ('SQLite', 'PostgreSQL')]


def validate(p):
    preset(p['product'])
    if p['owner'] and not re.fullmatch(r'[a-zA-Z0-9][a-zA-Z0-9-]{0,38}', p['owner']):
        raise ValueError('Use the GitHub account or organization login only.')
    if not p['project'].isprintable() or not 1 <= len(p['project']) <= 90:
        raise ValueError('Project title needs 1 to 90 printable characters.')
    if p['mode'] not in ('GitHub only','Custom stack') or p['visibility'] not in ('private','public') or p['license'] not in LICENSES:
        raise ValueError('Review provider mode, visibility and license.')
    for k in OPTIONS:
        if p['stack'][k] not in allowed(p, k):
            raise ValueError('Invalid choice for '+k)
    for k in NUMBERS:
        v = p['numbers'][k]
        if type(v) is not int or not (int(k in ('Seats','Months')) <= v <= 10000000):
            raise ValueError('Review '+k)
    for name, rate in p['rates'].items():
        if name not in TOOLS or not math.isfinite(rate) or not 0 <= rate <= 1000000:
            raise ValueError('Invalid monthly estimate.')


def estimate(p):
    validate(p)
    n, stack = p['numbers'], p['stack']
    lines, seen, total = [], set(), 0
    for role, name in stack.items():
        if name not in TOOLS:
            continue
        rate, unit, _, _ = TOOLS[name]
        if unit != 'env' and name in seen:
            continue
        seen.add(name)
        rate = p['rates'].get(name, rate)
        cost = rate * {'seat': n['Seats'], 'year': 1/12}.get(unit, 1)
        lines.append((name + (' / '+role if unit=='env' else ''), cost))
    if 'GitHub Actions' in seen and p['visibility']=='private':
        included = {'GitHub Free':2000, 'GitHub Team':3000}.get(stack['Source control'],0)
        lines.append(('Actions Linux excess minutes', max(0,n['Actions minutes']-included)*0.006))
    lines.append(('Additional monthly costs',n['Extra monthly USD']))
    total = sum(cost for _,cost in lines)
    upfront = n['One-time USD']+n['Build hours']*n['Hourly USD']
    return lines, total, upfront + total*n['Months']


def warnings(p):
    s = p['stack']
    if p['license'] in ('Undecided','Proprietary EULA','Custom'):
        yield 'Hold publication until license or EULA text and distribution rights are approved.'
    if s['Production']=='GitHub Releases':
        yield 'Releases distribute builds. Production hosting is still undecided.'
    if 'GitHub Pages (static demo)' in s.values():
        yield 'Pages is for eligible static demos, not a commercial SaaS backend. Check visibility and plan limits.'
    if s['Production']=='GitHub Pages (static demo)' and s['Backend']!='None':
        yield 'Server-side code needs a separate runtime.'
    if s['Domain']=='None' and s['DNS']!='None':
        yield 'Identify an existing registered domain before configuring DNS.'
    if s['Domain']=='Cloudflare Registrar' and s['DNS']!='Cloudflare DNS':
        yield 'Review Cloudflare registrar nameserver requirements.'
    if s['Monitoring']=='GitHub Actions logs':
        yield 'CI logs do not cover production availability. Define monitoring before launch.'
    if p['mode']=='Custom stack':
        yield 'Custom choices are planning only. Configure integrations separately.'
    if 'Stripe' in s.values():
        yield 'Add transaction fees to Extra monthly USD.'


def report(p):
    lines, total, horizon = estimate(p)
    n = p['numbers']
    out = ['# '+p['project'], '', 'Repository '+(p['owner'] or '<owner>')+'/'+p['product'],
           p['mode']+' | '+p['visibility']+' | '+p['license'], '', '## Decisions']
    out += ['- '+k+' = '+v for k,v in p['stack'].items()]
    out += ['', '## Monthly planning model (USD)', 'Illustrative allowances, not quotes. Verify region, plan limits and usage.']
    out += [f'- {k} = {v}' for k,v in n.items()]
    out += [f'- {name}  ${v:,.2f}' for name,v in lines]
    out += [f'Monthly ${total:,.2f} | {n["Months"]} months including build ${horizon:,.2f}',
            f'Monthly budget remaining ${n["Monthly budget USD"]-total:,.2f}',
            'One shared subscription per service. Environments billed separately. Annual renewals amortized.',
            'Assumes standard Linux runners, unused included minutes and standard public builds.',
            'Add tax, traffic, storage, AI usage, backups, support and paid tests where applicable.',
            '', '## Review before launch', *['- '+x for x in warnings(p)], '',
            '## Provider references']
    for name in dict.fromkeys(p['stack'].values()):
        if name in TOOLS:
            _, _, docs, price = TOOLS[name]
            out.append(f'- {name} [Developer or service docs]({docs}) | [Pricing or plans]({price})')
    return '\n'.join(out)+'\n'


def backlog(p, features, issues):
    rows = []
    for kind, text, role in [('feature',features,'Feature tracking'),('issue',issues,'Issue tracking')]:
        if p['stack'][role]=='None':
            continue
        for line in text.splitlines():
            title = line.strip()
            if title:
                if len(title)>150 or not title.isprintable() or title[0] in '=+-@':
                    raise ValueError('Use printable titles up to 150 characters without formula prefixes.')
                rows.append(dict(kind=kind,title=title,tracker=p['stack'][role]))
    if len(rows)>50 or len({(i['kind'], i['title'].casefold()) for i in rows}) != len(rows):
        raise ValueError('Use at most 50 unique work items.')
    return rows


def export(folder, p, brief, items):
    validate(p)
    folder = Path(folder).expanduser().resolve(strict=True)/p['product']
    folder.mkdir(mode=0o700)
    table = io.StringIO()
    writer = csv.DictWriter(table, fieldnames=['kind','title','tracker'])
    writer.writeheader()
    writer.writerows(items)
    bundle = {'schema':1,'plan':p,'items':items}
    # The SDLC master orchestrator inventories inputs/. Keep unreviewed titles out of issue bodies.
    matrix = io.StringIO()
    providers = csv.writer(matrix)
    providers.writerow(['service','USD allowance','unit','reference','plans'])
    for name,(rate,unit,docs,pricing) in TOOLS.items():
        providers.writerow([name,p['rates'].get(name,rate),unit,docs,pricing])
    files = {'product.json':json.dumps(bundle,indent=2), 'MVP.md':report(p)+'\n## Brief\n'+brief+'\n',
             'backlog.csv':table.getvalue(), 'REVIEW.md':'# Release checks\n\n'+
             '\n'.join('- [ ] '+x for x in ['Approve scope and acceptance criteria','Review license and ownership',
             'Review repository access and Copilot policies','Check CI, functional QA, security and load thresholds',
             'Approve environment, budget, domain and TLS','Verify rollback, backups and monitoring','Approve production release'])}
    files['comparison.md'] = '# Stack comparisons in USD\n\n~~~text\n'+compare(p)+'\n~~~\n'
    files['providers.csv'] = matrix.getvalue()
    files['inputs/product-scope.md'] = '# '+p['project']+'\n\n'+brief+'\n\n## Proposed work\n\n' + ''.join(
        '- '+i['kind']+' | '+i['title']+'\n' for i in items)
    files['inputs/technology-decisions.md'] = report(p)
    (folder/'inputs').mkdir(mode=0o700)
    for name,content in files.items():
        path = folder/name
        with path.open('x', encoding='utf8', newline='') as stream:
            stream.write(content)
        if path.read_bytes()!=content.encode():
            raise OSError('Read-back failed. Inspect the draft directory.')
    return folder


def compare(p):
    """Show the whole-plan effect of replacing one role, keeping other decisions fixed."""
    current = estimate(p)[1]
    lines = [f'Base USD {current:.2f}/month. Each row changes ONE role.',
             'A shared subscription remains charged until its last user role changes.',
             'Select Custom stack for non-GitHub choices. Rates are editable assumptions.']
    for role in OPTIONS:
        lines += ['', role+' | current: '+p['stack'][role]]
        for name in allowed(p, role):
            scenario = dict(p, stack={**p['stack'],role:name})
            _, monthly, horizon = estimate(scenario)
            lines.append(f'{name}   {monthly:.2f}/mo ({monthly-current:+.2f})   {horizon:.2f} total USD')
    return '\n'.join(lines)
