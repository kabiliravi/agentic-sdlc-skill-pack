"""Scaffold a portable interactive CLI skill in an existing checkout."""
import argparse
import json
import re
import shutil
import tempfile
from pathlib import Path
from ui import Jump, UI

HERE = Path(__file__).resolve().parent
ASSETS = HERE.parent / 'assets'


def plan(repo, name, brief, tools, root):
    repo = Path(repo).expanduser().resolve(strict=True)
    if not (repo / '.git').exists():
        raise ValueError('Choose a Git checkout root')
    if len(name) > 64 or not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', name):
        raise ValueError('Use a lowercase kebab-case name of up to 64 characters')
    if not brief.strip() or len(brief) > 850 or any(c in brief for c in '<>\r\n'):
        raise ValueError('Use one non-secret sentence, at most 850 characters, without angle brackets')
    if any(not re.fullmatch('[a-zA-Z0-9][a-zA-Z0-9_.+-]*', t) for t in tools):
        raise ValueError('Use executable names separated by spaces, without paths or arguments')
    if not re.fullmatch(r'(?:\.agents/skills|skills|\.github/skills|\.claude/skills)(?:/[a-zA-Z0-9_-]+)*', root):
        raise ValueError('Choose a skills directory and optional category')
    dest = repo / root / name
    if dest.resolve() != dest or dest.is_symlink() or dest.exists():
        raise ValueError('Destination linked or already present. Choose a fresh name.')
    for folder in ('.agents/skills','skills','.github/skills','.claude/skills'):
        if any((repo / folder).rglob(name + '/SKILL.md')):
            raise ValueError('This skill name already exists in the checkout')
    print('New directory', dest, '| local read-only starter | required tools', tools)
    return dest


def create(repo, name, brief, tools, root, apply=False):
    dest = plan(repo, name, brief, tools, root)
    if not apply:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage = Path(temp) / name
        (stage / 'scripts').mkdir(parents=True)
        (stage / 'references').mkdir()
        shutil.copyfile(HERE / 'ui.py', stage / 'scripts/ui.py')
        source = (ASSETS / 'cli.py').read_text('utf8').replace('__TOOLS__', repr(tools))
        compile(source, 'cli.py', 'exec')
        (stage / 'scripts/cli.py').write_text(source, encoding='utf8')
        (stage / 'references/plan.md').write_text(brief + '\n', encoding='utf8')
        desc = json.dumps('Use for this request in read-only planning mode. ' + brief, ensure_ascii=False)
        (stage / 'SKILL.md').write_text(f"""---
name: {name}
description: {desc}
---

# {name}

Review [the plan](references/plan.md) and run `python scripts/cli.py` from this skill with Python 3.10+.
This starter checks local prerequisites and displays the plan. It performs no service changes.

## Verification and rollback

Confirm the host and executable paths. Never paste secrets in the plan.
Use F to forget local preferences. Remove only this new folder to uninstall after backing up changes.
""", encoding='utf8')
        for ext in ('sh','ps1','bat'):
            launcher = stage / ('start.' + ext)
            launcher.write_bytes((ASSETS / launcher.name).read_bytes().replace(b'\r\n', b'\n'))
            if ext == 'sh':
                launcher.chmod(0o755)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        stage.rename(dest)
    return dest


def wizard():
    ui = UI('interactive-cli-skill-creator')
    fields = [('Local Git checkout','repo',str(Path.cwd())), ('Skill directory','root','.agents/skills'),
              ('Skill name','name',''), ('Public task description (no secrets)',None,''),
              ('Required executables, space separated','tools','')]
    while True:
        try:
            actions = [('N','✨','New interactive skill')]
            if 'step' in ui.data:
                actions.append(('R','🔄','Resume at ' + str(ui.data['step'])))
            action = ui.menu('CLI skill creator', actions + [('F','🧹','Forget defaults')], root=True)
            if action == 'F':
                ui.data.clear()
                ui.state.unlink(missing_ok=True)
                continue
            i = min(3, ui.data.get('step', 0)) if action == 'R' else 0
            values = [ui.data.get(k, d) for _, k, d in fields]
            while i >= 0:
                try:
                    if i < len(fields):
                        label, key, default = fields[i]
                        ui.remember('step', i)
                        values[i] = ui.ask(label, key, default)
                        i += 1
                        continue
                    repo, root, name, brief, tools = values
                    args = repo, name, brief, tools.split(), root
                    create(*args)
                    if ui.ask('Type CREATE to write only this new directory') == 'CREATE':
                        create(*args, apply=True)
                        ui.event('created')
                        ui.data.pop('step', None)
                        ui.remember('name', name)
                        print('Starter ready. Implement and test the requested actions before release.')
                    break
                except Jump as jump:
                    if jump.args[0] in ('BACK','/back'):
                        i -= 1
                    else:
                        break
                except (ValueError, OSError) as exc:
                    ui.event('validation_failed')
                    print(exc)
                    i = 0
        except Jump:
            continue


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo')
    p.add_argument('--root', default='.agents/skills')
    p.add_argument('--name')
    p.add_argument('--brief')
    p.add_argument('--tools', nargs='*', default=[])
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    try:
        if args.repo and args.name and args.brief:
            create(args.repo, args.name, args.brief, args.tools, args.root, args.apply)
        elif args.repo or args.name or args.brief or args.apply:
            p.error('Supply --repo, --name and --brief together')
        else:
            wizard()
    except (KeyboardInterrupt, EOFError):
        print('\nStopped.')
    except (ValueError, OSError) as exc:
        p.exit(1, str(exc) + '\n')
