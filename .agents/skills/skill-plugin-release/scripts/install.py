"""Install the extracted bundle into a project without overwriting files."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parent
DEST = dict(codex='.agents/skills', antigravity='.agents/skills',
            claude='.claude/skills', copilot='.github/skills')


def safe(base, name):
    path = base
    if not name or '\\' in name or ':' in name or '..' in PurePosixPath(name).parts or name.startswith('/'):
        raise ValueError('Unsafe path')
    for part in PurePosixPath(name).parts:
        path /= part
        if path.is_symlink() or path.resolve() != path:
            raise ValueError(f'Linked path {path}')
    return path


def install(project, client, apply=False, samples=False):
    project = Path(project).resolve(strict=True)
    if not project.is_dir() or project == ROOT:
        raise ValueError('Choose a separate existing workspace')
    todo = []
    for name, expected in json.loads((ROOT / 'files.json').read_text('utf8')).items():
        src = safe(ROOT, name)
        if hashlib.sha256(src.read_bytes()).hexdigest() != expected:
            raise ValueError(f'Changed bundle file {name}')
        if name.startswith('skills/'):
            dirs = set(DEST.values()) if client == 'all' else [DEST[client]]
            targets = [d + '/' + name[7:] for d in sorted(dirs)]
        elif samples and name.startswith('samples/'):
            targets = [name[8:]]
        else:
            continue
        for target in targets:
            dst = safe(project, target)
            if dst.exists():
                if not dst.is_file() or dst.read_bytes() != src.read_bytes():
                    raise FileExistsError(f'Conflict at {dst}. Back up and move the existing version first.')
                continue
            todo.append((src, dst))
    print(project, client, len(todo), 'new files')
    for _, dst in todo:
        print('+', dst.relative_to(project))
    if apply:
        for src, dst in todo:
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open('xb') as out:
                out.write(src.read_bytes())
            if dst.suffix == '.sh':
                dst.chmod(0o755)
        print('Installed. Reopen the project in your client.')
    else:
        print('Preview only. Review files before adding --apply.')
    return len(todo)


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('client', choices=[*DEST, 'all'])
    p.add_argument('project', type=Path)
    p.add_argument('--apply', action='store_true')
    p.add_argument('--samples', action='store_true', help='also copy bundled project templates')
    import sys
    if len(sys.argv) == 1 and sys.stdin.isatty():
        try:
            for key, client in zip('CAGP', DEST):
                print(f'[{key}] {client}')
            print('[L] All clients   [X] Exit')
            client = dict(zip('CAGPL', [*DEST, 'all'])).get(input('Client > ').strip().upper())
            if not client:
                p.exit()
            project = input('Existing project directory > ').strip().strip('"')
            if not project:
                p.exit()
            samples = (ROOT / 'samples').is_dir() and input('Include sample templates? [y/N] ').lower() == 'y'
            if install(project, client, False, samples) and input('Type INSTALL to proceed > ') == 'INSTALL':
                install(project, client, True, samples)
            p.exit()
        except (ValueError, OSError) as exc:
            p.exit(1, str(exc) + '\\n')
        except (EOFError, KeyboardInterrupt):
            p.exit(1, 'Cancelled')
    args = p.parse_args()
    try:
        install(args.project, args.client, args.apply, args.samples)
    except (ValueError, OSError) as exc:
        p.exit(1, str(exc) + '\n')
