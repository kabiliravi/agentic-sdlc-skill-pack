"""Build a local Agent Skills release from a Git working tree. Python 3.10+ and PyYAML."""
import argparse
import hashlib
import io
import json
import re
import subprocess
import zipfile
from pathlib import Path
from install import safe

HERE = Path(__file__).resolve().parent
SLUG = r'[a-z0-9]+(?:-[a-z0-9]+)*'
ROOTS = ['.agents/skills', 'skills', '.claude/skills', '.github/skills']
SKIP = {'node_modules', 'build', 'dist', 'tmp', 'temp', 'logs', 'outputs', '__pycache__', 'venv'}


def encode(obj):
    return (json.dumps(obj, indent=2, sort_keys=True) + '\n').encode()


def collect(repo, name, version, source=None):
    import yaml
    if not hasattr(yaml, 'safe_load'):
        raise ImportError('Install PyYAML in your active Python environment')
    if not re.fullmatch(SLUG, name) or len(name) > 64 or not re.fullmatch(r'(?:0|[1-9]\d*)(?:\.(?:0|[1-9]\d*)){2}', version):
        raise ValueError('Use a lowercase kebab-case name and version like 1.2.0')
    if not (repo / '.git').exists():
        raise ValueError('Select the root of a local Git checkout')
    files = {}
    paths = subprocess.check_output(['git', '-C', str(repo), 'ls-files', '-z', '--cached',
                                     '--others', '--exclude-standard']).decode().split('\0')
    paths = sorted(set(x for x in paths if x and (repo / x).exists()))
    roots = [source] if source else ROOTS
    leaves = [x[:-9] for x in paths if x.endswith('/SKILL.md')
              and any(x.startswith(r.rstrip('/') + '/') for r in roots)]
    if not leaves:
        raise ValueError('No skills found. Specify --source relative to the checkout.')
    seen = set()
    for leaf in leaves:
        slug = leaf.split('/')[-1]
        if slug in seen or any(leaf.startswith(other + '/') for other in leaves):
            raise ValueError('Duplicate or nested skill ' + slug + '. Select one --source.')
        seen.add(slug)
        data = safe(repo, leaf + '/SKILL.md').read_text('utf-8-sig').splitlines()
        if not data or data[0] != '---' or '---' not in data[1:]:
            raise ValueError('Missing frontmatter ' + leaf)
        try:
            meta = yaml.safe_load('\n'.join(data[1:data.index('---', 1)]))
        except yaml.YAMLError:
            raise ValueError('Invalid YAML ' + leaf) from None
        if (not re.fullmatch(SLUG, slug) or len(slug) > 64 or not isinstance(meta, dict)
                or meta.get('name') != slug or not isinstance(meta.get('description'), str)
                or not 1 <= len(meta['description'].strip()) <= 1024):
            raise ValueError('Invalid skill name or description ' + leaf)
        for path in paths:
            if not path.startswith(leaf + '/'):
                continue
            rel = path[len(leaf)+1:]
            if any(p.startswith('.') or p.lower() in SKIP for p in rel.split('/')):
                continue
            if re.search(r'(?i)(\.(log|pyc|pem|key|pfx|p12|zip|env|sqlite|bak)|/(credentials|secrets|state)\.json)$', path):
                continue
            files['skills/' + slug + '/' + rel] = safe(repo, path).read_bytes()
        for parent in leaf.split('/')[:-1]:
            if re.fullmatch('[0-9]{2}-[a-z0-9-]+', parent):
                files.setdefault('skills/' + slug + '/phase.txt', parent.encode())
                break
    # Keep only the catalog's reviewed entry points when flattening the tree.
    for root in roots:
        for rel in ('start.bat', 'start.ps1', 'start.sh', 'common/catalog.py', 'common/README.md', 'common/text_editor.py',
                    'common/skill_ui.py', 'common/skill_ai.py', 'common/enterprise_ai.py', 'common/retrieval_cases.json', 'common/skill_vault.py', 'common/target.py', 'common/phase.py', 'common/workbook.py', 'common/devops.py'):
            path = root.rstrip('/') + '/' + rel
            if path in paths and root.rstrip('/') + '/common/catalog.py' in paths:
                key = 'skills/' + rel
                data = safe(repo, path).read_bytes()
                if key in files and files[key] != data:
                    raise ValueError('Conflicting shared runtime. Choose one --source.')
                files[key] = data
    for path in ('LICENSE', 'COPYING', 'LICENSE.md', 'NOTICE', 'COPYRIGHT',
                 'COMMERCIAL-LICENSING.md', 'GENERATED-OUTPUTS.md', 'THIRD-PARTY-NOTICES.md',
                 'TRADEMARKS.md', 'CONTRIBUTING.md', 'legal/README.md', 'legal/CONTRIBUTION-POLICY.md',
                 'legal/INDIVIDUAL-CLA.md', 'legal/CORPORATE-CLA.md', 'legal/LICENSING-FAQ.md',
                 'templates/generated-release-notes.md'):
        if path in paths:
            files[path] = safe(repo, path).read_bytes()
    if 'skill-samples.json' in paths:
        for path, digest in json.loads(safe(repo, 'skill-samples.json').read_text('utf8')).items():
            content = safe(repo, path).read_bytes().replace(b'\r\n', b'\n')
            if hashlib.sha256(content).hexdigest() != digest:
                raise ValueError('Review changed sample before updating approved hash ' + path)
            files['samples/' + path] = content
    manifest = dict(name=name, version=version, description=f'{name} agent skills')
    files['.claude-plugin/plugin.json'] = encode(manifest)
    files['plugin.json'] = encode(dict(manifest, **{'$schema': 'https://agent-plugins.org/schemas/1.0.0/plugin.schema.json'}))
    files['install.py'] = (HERE / 'install.py').read_bytes()
    files['INSTALL.md'] = (HERE.parent / 'references/INSTALL.md').read_bytes()
    if len(set(k.casefold() for k in files)) != len(files):
        raise ValueError('Case-insensitive path collision')
    for k, content in files.items():
        if k.endswith('.sh'):
            files[k] = content.replace(b'\r\n', b'\n')
        if re.search(rb'-----BEGIN [A-Z ]*PRIVATE KEY-----|gh[pousr]_[A-Za-z0-9]{36,}|AKIA[A-Z0-9]{16}', content):
            raise ValueError('Review possible secret in ' + k)
    files['files.json'] = encode({k: hashlib.sha256(v).hexdigest() for k, v in files.items()})
    return files, len(seen)


def build(repo, name, version, source=None, apply=False, output='build'):
    repo = Path(repo).resolve(strict=True)
    files, count = collect(repo, name, version, source)
    dest = safe(repo, output) / f'{name}-{version}.zip'
    print(count, 'skills |', len(files), 'files |', dest)
    if not apply:
        print(*sorted(files), sep='\n')
        print('Preview only. Review working-tree contents before using --apply.')
        return
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, 'w') as z:
        for path, content in sorted(files.items()):
            entry = zipfile.ZipInfo(path)
            entry.external_attr = (0o100755 if path.endswith('.sh') else 0o100644) << 16
            z.writestr(entry, content, zipfile.ZIP_DEFLATED)
    with zipfile.ZipFile(buf) as z:
        if z.testzip() or any(z.read(k) != v for k, v in files.items()):
            raise ValueError('ZIP verification failed')
    dest.parent.mkdir(exist_ok=True, parents=True)
    with dest.open('xb') as out:
        out.write(buf.getvalue())
    print('SHA256', hashlib.sha256(dest.read_bytes()).hexdigest())
    return dest


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', default='.')
    p.add_argument('--name')
    p.add_argument('--source')
    p.add_argument('--version')
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    try:
        repo = Path(args.repo).resolve()
        name = args.name or repo.name.lower().replace('_', '-')
        if not args.version:
            args.version = input('Release version (e.g. 1.1.0) > ').strip()
            build(repo, name, args.version, args.source)
            args.apply = input('Create this local archive? Type BUILD > ') == 'BUILD'
            if not args.apply:
                p.exit()
        build(repo, name, args.version, args.source, args.apply)
    except (ValueError, OSError, subprocess.CalledProcessError, ImportError) as exc:
        p.exit(1, str(exc) + '\n')
