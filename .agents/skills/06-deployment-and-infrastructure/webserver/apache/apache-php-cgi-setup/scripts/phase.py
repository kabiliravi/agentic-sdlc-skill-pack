"""Shared SDLC artifact workspace. Never execute supplied project content."""
import csv
from datetime import datetime, timezone
import hashlib
import io
import json
import os
from pathlib import Path
import platform
import re
import sys
import textwrap

from runtime import UI, Jump, open_setup, ui as console
from target import select_target
from preflight import discover, versions, REQUIRED, OPTIONAL

CONFIG = ['config/project.yaml', 'config/enterprise-standards.yaml', 'schemas/artifact-contract.md']
META = {'version': '1.0.0', 'license': 'GPL-3.0-only', 'author': 'Nasim Kabiliravi',
        'email': 'kabiliravi@gmail.com', 'website': 'https://kabiliravi.com',
        'linkedin': 'https://www.linkedin.com/in/nasim-kabi-liravi/'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def token(value):
    require(re.fullmatch('[a-z][a-z0-9-]{0,61}', value), 'Use a lowercase slug, up to 62 characters.')
    return value


def csv_file(header, rows):
    data = io.StringIO(newline='')
    writer = csv.writer(data, lineterminator='\n')
    writer.writerow(header.split())
    for row in rows:
        writer.writerow([("'" + str(v)) if isinstance(v, str) and v.lstrip().startswith(
            ('=', '+', '-', '@')) else v for v in row])
    return data.getvalue()


def digest(data):
    return hashlib.sha256(data).hexdigest()


def checked(root, rel):
    path = root / rel
    require(bool(rel) and not Path(rel).anchor and '..' not in Path(rel).parts
            and ':' not in rel and path.resolve() == path and path.is_relative_to(root)
            and not path.is_symlink(), 'Use a project-relative path without links or traversal.')
    return path


class Project:
    def __init__(self, root, ui):
        self.root = root.resolve(strict=True)
        require(self.root.is_dir(), 'Choose an existing project directory.')
        self.ui = ui
        self.sources = {}
        self.gaps = []
        for name in CONFIG:
            if checked(self.root, name).is_file():
                self.read(name)
            else:
                self.gaps.append('Missing ' + name)

    def ask(self, label, default='', *, manual=False):
        key = None if manual else 'input:' + label
        value = self.ui.ask(label, field=key, default=default)
        require(value and value.isprintable(), 'A printable value is required.')
        return value

    def read(self, rel):
        path = checked(self.root, rel)
        require(not any(part.startswith('.') for part in Path(rel).parts)
                and path.suffix.lower() not in ('.pem','.key','.env','.pfx','.p12'),
                'Use a nonsecret project input.')
        require(path.is_file() and path.stat().st_size <= 32*1024*1024,
                'Select an existing file up to 32 MiB.')
        data = path.read_bytes()
        self.sources[rel] = digest(data)
        return data

    def rows(self, fields, source):
        print('CSV columns:', fields.replace(' ', ','))
        exists = checked(self.root, source).is_file()
        label = 'Project-relative CSV, or - for manual entry' if exists else 'Project-relative CSV, or Enter for manual entry'
        key = 'input:csv:' + source
        rel = self.ui.ask(label, default=self.ui.data.get(key, source if exists else ''))
        if rel == '-':
            rel = ''
        names = fields.split()
        if rel:
            reader = csv.DictReader(io.StringIO(self.read(rel).decode('utf-8-sig')))
            self.ui.remember(key, rel)
            require(set(names) <= set(reader.fieldnames or []), 'Required CSV columns missing.')
            rows = [tuple((row[n] or '').strip() for n in names) for row in reader]
        else:
            rows = []
            while True:
                rows.append(tuple(self.ask(name.replace('_', ' '), manual=True) for name in names))
                if self.ui.ask('Add another row? Y or Enter to finish').upper() != 'Y':
                    break
        require(rows and all(v and v.isprintable() for row in rows for v in row),
                'Supply at least one row with all required values.')
        return rows


def prepare(project, slug, generate):
    print('Draft only. Use approved, nonsecret inputs. No external writes.')
    results = generate(project)
    require(results, 'No artifacts generated.')
    files = {}
    for name, content in results.items():
        checked(project.root, 'outputs/' + name)
        files[name] = content.encode('utf8') if isinstance(content, str) else content
    now = datetime.now(timezone.utc)
    manifest = {'skill': slug, 'generated_at': now.isoformat(), 'mode': 'draft',
                'approval': 'pending', 'metadata': META, 'sources': project.sources,
                'assumptions': project.gaps, 'outputs': {k:digest(v) for k,v in files.items()}}
    key = 'cli-manifests/' + slug + '-' + now.strftime('%Y%m%dT%H%M%S%fZ') + '.json'
    files[key] = (json.dumps(manifest, indent=2) + '\n').encode()
    for gap in project.gaps:
        print('Review:', gap)
    print('Project', project.root)
    for name, content in files.items():
        dest = checked(project.root, 'outputs/' + name)
        print('CONFLICT' if dest.exists() else 'NEW', name, len(content), 'bytes', digest(content)[:12])
        if name != key and not name.endswith('.xlsx'):
            for line in content.decode('utf8', 'replace').splitlines()[:4]:
                print('  ', ''.join(ch for ch in line[:106] if ch.isprintable()))
    return files


def save(project, files):
    paths = {name: checked(project.root, 'outputs/' + name) for name in files}
    for path in paths.values():
        require(not path.exists(), 'Output exists. Review it or select a fresh project folder.')
    if project.ui.ask('Type WRITE to create these new draft files') != 'WRITE':
        print('Cancelled.')
        return False
    for name, checksum in project.sources.items():
        require(digest(checked(project.root, name).read_bytes()) == checksum, 'Source changed. Preview again.')
    project.ui.event('write_pending')
    for name, path in paths.items():
        checked(project.root, 'outputs/' + name)
        path.parent.mkdir(parents=True, exist_ok=True)
        with path.open('xb') as stream:
            stream.write(files[name])
        require(digest(path.read_bytes()) == digest(files[name]), 'Readback failed. Inspect partial output.')
    project.ui.event('write_verified')
    print('Draft files verified. Review assumptions and approval gates before use.')
    return True


def verify(root, slug):
    folder = checked(root, 'outputs/cli-manifests')
    latest = max(folder.glob(slug + '-*.json'), default=None)
    require(latest, 'No saved manifest for this skill in this project.')
    entry = checked(root, latest.relative_to(root).as_posix())
    manifest = json.loads(entry.read_text('utf8'))
    require(manifest['skill'] == slug and manifest['outputs'], 'Unexpected manifest.')
    for name, checksum in manifest['outputs'].items():
        require(digest(checked(root, 'outputs/' + name).read_bytes()) == checksum, 'Output checksum mismatch.')
    print('Verified', len(manifest['outputs']), 'outputs against', latest.name)


def guide(folder):
    lines = (folder/'SKILL.md').read_text('utf-8-sig').splitlines()
    if console.VT:
        width = console.size()[0]
        with console.screen():
            console.reader(folder.name, [s for line in lines for s in
                           (textwrap.wrap(line, width) or [''])], console.key)
    else:
        print('\n'.join(lines))


def workspace(folder):
    return next((p.parent.parent if p.parent.name in ('.agents', '.github', '.claude')
                 else p.parent for p in folder.parents if p.name == 'skills'), None)


def launch(entry, title, generate, issue_flow=None):
    folder = Path(entry).resolve().parents[1]
    def main():
        ui = UI(folder.name)
        root = workspace(folder)
        saved = ui.data.get('project')
        if isinstance(saved, str) and Path(saved).is_absolute() and Path(saved).is_dir():
            root = Path(saved).resolve()
        pending = None
        while True:
            try:
                menu = [('G', '>', 'Preview ' + title), ('O', '>', 'Choose project folder'),
                        ('T', '>', 'Verify last saved outputs'), ('D', '>', 'Check project and tools'),
                        ('C', '>', 'Check versions on trusted PATH'), ('P', '>', 'Read full workflow')]
                if issue_flow:
                    menu.insert(0, ("I",">","Feedback and issue wizard"))
                if pending:
                    menu.insert(1, ('W', '+', 'Write previewed draft files'))
                menu.append(('F','-', 'Forget last action and preview'))
                print('Host', platform.node(), '| Project', root or 'Choose a project on this host')
                if '--on-target' not in sys.argv and (folder/'scripts/devops.py').is_file():
                    menu.append(('B','>', 'Browse agentic-devops'))
                action = ui.workflow(folder.name, menu, transient=('W',))
                if action == 'I' and issue_flow:
                    issue_flow(ui)
                    continue
                if action == 'B':
                    from devops import open_devops
                    open_devops()
                    continue
                if action == 'F':
                    pending = None
                    root = workspace(folder)
                    continue
                if action == 'P':
                    guide(folder)
                    continue
                if action == 'C':
                    versions()
                    continue
                if action == 'O' or not root:
                    raw = ui.ask('Existing project directory on this host', default=ui.data.get('project', ''))
                    if not raw:
                        continue
                    path = Path(raw).expanduser().resolve(strict=True)
                    require(path.is_dir(), 'Choose a directory.')
                    if path != root:
                        ui.data = {k:v for k,v in ui.data.items() if not k.startswith('input:')}
                    ui.remember('project', str(path))
                    root, pending = path, None
                    if action == 'O':
                        continue
                if action == 'G':
                    pending = None
                    project = Project(root, ui)
                    pending = (project, prepare(project, folder.name, generate))
                    ui.event('preview')
                elif action == 'W' and pending:
                    if save(*pending):
                        pending = None
                elif action == 'T':
                    verify(root, folder.name)
                    ui.event('checked')
                elif action == 'D':
                    ui.prerequisites(REQUIRED, discover())
                    project = Project(root, ui)
                    print('Project files found:', ', '.join(project.sources) or 'none')
                    print(*project.gaps, sep='\n')
                    ui.event('discovery')
            except Jump:
                continue
            except (ValueError, OSError, KeyError, TypeError, csv.Error, ArithmeticError) as error:
                ui.event('failed')
                print(str(error) if type(error) is ValueError else type(error).__name__,
                      'Check inputs and any partial files before retrying.')
    try:
        tools = set(REQUIRED + OPTIONAL)
        setup = {k:name for k,name,commands in [('D','docker-setup',{'docker'}),
                  ('J','java',{'java','javac'}),('Y','python',{'python','python3'})]
                 if commands & tools}
        select_target(entry, main, setup, open_setup)
    except (KeyboardInterrupt, EOFError):
        print('Stopped. Check any pending output.')
