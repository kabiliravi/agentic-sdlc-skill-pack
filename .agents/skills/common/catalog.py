"""Interactive skill catalog. Only run trusted launchers from this checkout."""
import os
from pathlib import Path
import re
import subprocess
import sys
import skill_ui as ui

ROOT = Path(__file__).resolve().parents[1]
KEYS = 'ABCDEFGHIJKLMNOPQRSTUVWY'


def catalog(root=ROOT):
    return sorted(p.parent for p in root.rglob('SKILL.md')
                  if p.is_file() and p.resolve() == p and not any(part.startswith('.') for part in p.relative_to(root).parts)
                  and re.fullmatch('[a-z0-9-]+', p.parent.name))


def command(folder):
    for script in ('scripts/cli.py', 'scripts/workflow.py', 'scripts/create.py'):
        if (folder/script).is_file() and (folder/script).resolve() == folder/script:
            return [sys.executable, '-B', script]
    launcher = 'start.bat' if os.name == 'nt' else 'start.sh'
    if (folder/launcher).is_file() and (folder/launcher).resolve() == folder/launcher:
        return ['cmd.exe', '/d', '/c', 'start.bat'] if os.name == 'nt' else ['sh', 'start.sh']


def open_skill(folder):
    args = command(folder)
    if args:
        print('Opening', folder.name, '| Exit the child menu to return.', flush=True)
        if folder.name == 'jenkins' and sys.version_info < (3, 11):
            print('Jenkins requires Python 3.11+. Reopen the catalog with that interpreter.')
            return
        result = subprocess.run(args, cwd=folder, env=dict(os.environ, SKILL_RETURN_TO='skills'))
        if result.returncode:
            print('Child exited with status', result.returncode)
        return
    data = (folder/'SKILL.md').read_text('utf-8-sig')
    lines = [re.sub('[^ -~]', '?', line.expandtabs(4)) for line in data.splitlines()]
    if ui.VT:
        with ui.screen():
            ui.reader(folder.name + ' / SKILL.md', lines or ['(empty)'], ui.key)
    else:
        print('\n'.join(lines))


def phase(folder):
    parts = folder.relative_to(ROOT).parts
    name = parts[0] if len(parts) > 1 else ''
    marker = folder/'phase.txt'
    if not name and marker.is_file() and marker.resolve() == marker:
        name = marker.read_text('utf8').strip()
    return name if re.fullmatch('[0-9]{2}-[a-z0-9-]+', name) else ''


def label(folder, prefix=''):
    kind = 'CLI  ' if command(folder) else 'Guide'
    return f'{prefix}{kind}  {folder.name}'


def choose(items, cursor, title, back, toggle):
    width, height = ui.size()
    page = min(len(KEYS), height) if ui.VT else len(KEYS)
    start = cursor//page*page
    visible = items[start:start+page]
    rows = []
    for i, (description, _) in enumerate(visible):
        mark = '>' if start+i == cursor else ' '
        rows.append(mark + ui.paint(f'[{KEYS[i]}]', '30;106') + ' ' +
                    ui.paint(description[:width-5].ljust(width-5), '97;44' if mark == '>' else '0'))
    shortcuts = ['Enter Open'] + ([toggle] if toggle else []) + ['! Guide', '@ AI help', 'Z Logs','X Back' if back else 'X Exit']
    if ui.VT:
        ui.frame(title, rows, '? Help  |  Up/Down  PgUp/PgDn  |  Letter or Enter',
                 shortcuts, cursor, len(items))
        answer = ui.key().upper()
    else:
        print(title, *rows, '  '.join(shortcuts), 'PGUP/PGDN pages', sep='\n', flush=True)
        # Leave following input for a launched child process.
        raw = bytearray()
        while True:
            char = os.read(sys.stdin.fileno(), 1)
            if not char:
                raise EOFError
            if char == b'\n':
                break
            raw.extend(char)
        answer = raw.decode('ascii', 'ignore').strip().upper()
    if toggle and answer == 'TAB':
        return cursor, 'toggle'
    if answer in ('X','BACK'):
        return cursor, 'exit'
    if answer == '?':
        selected = items[cursor][1]
        if isinstance(selected, Path):
            ui.show_help(selected.name, ui.help_text(selected/'README.md') or ui.help_text(selected/'SKILL.md'), inside=True)
        else:
            ui.show_help('Catalog', 'Enter opens the highlighted phase or linked catalog. X returns. Select a skill and press ? to read its guide.', inside=True)
        return cursor, None
    if answer == '!':
        return cursor, 'guide'
    if answer == '@':
        return cursor, 'ai'
    if answer in ('Z','LOG'):
        return cursor, 'logs'
    if answer == 'ENTER':
        return cursor, 'open'
    if answer and answer in KEYS[:len(visible)] and len(answer) == 1:
        return start + KEYS.index(answer), 'open'
    return ui.move(answer, cursor, page, len(items)), None


def product_help(name, folder, evidence=''):
    import skill_ai
    providers = skill_ai.PROVIDERS
    try:
        if name == 'agentic-software-product-builder':
            skill_ai.PROVIDERS = {'H': providers['H']}
        skill_ai.help_session(name, folder, evidence=evidence)
    finally:
        skill_ai.PROVIDERS = providers


def walkthrough(folder):
    """Track operator-reviewed steps in memory. Never interpret guide text as commands."""
    guide = folder / 'README.md'
    if not guide.is_file() or guide.resolve() != guide:
        print('No local walkthrough available.')
        return
    section = guide.read_text('utf8').partition('## Walk through the task')[2].split('\n## ', 1)[0]
    steps = re.findall(r'^\d+\. (.+)$', section, re.M)
    if not steps:
        print('No numbered steps. Open the skill guide for instructions.')
        return
    index = reviewed = 0
    while True:
        step = ''.join(ch for ch in steps[index] if ch.isprintable())
        print(f'\n{folder.name} | {index+1}/{len(steps)} | {reviewed} reviewed')
        print(step)
        rows = [('O', '>', 'Open skill and return here on exit'),
                ('A', '?', 'Ask AI about this step'), ('Z', '>', 'Read session logs')]
        if index:
            rows.append(('P', '<', 'Previous step'))
        if index < reviewed and index+1 < len(steps):
            rows.append(('N', '>', 'Next unlocked step'))
        elif index == reviewed:
            rows.append(('D', '>', 'Mark reviewed and advance'))
        rows.append(('X', '<', 'Return to catalog'))
        if ui.TTY:
            action = ui.menu_key('Developer walkthrough', rows, ui.key, folder=folder)
        else:
            for key, _, label in rows:
                print(f'[{key}] {label}')
            action = ui.key().upper()
        if action in ('BACK', 'MAIN', 'X'):
            return
        if action == 'O':
            open_skill(folder)
        elif action in ('A', '@'):
            product_help(folder.name, folder, evidence=f'Guide step {index+1}: {step}')
        elif action in ('Z', 'LOG'):
            ui.view_logs([folder.name])
        elif action == 'P' and index:
            index -= 1
        elif action == 'N' and index < reviewed and index+1 < len(steps):
            index += 1
        elif action == 'D' and index == reviewed:
            reviewed += 1
            index = min(reviewed, len(steps)-1)
            if reviewed == len(steps):
                print('Walkthrough reviewed. Verify operational results separately.')


def main():
    group = ''
    flat = False
    positions = {}
    state = ui.Defaults('catalog-' + ROOT.parent.parent.name.lower())
    while True:
        folders = catalog()
        if not folders:
            print('No skills found.')
            return
        groups = {}
        for folder in folders:
            groups.setdefault(phase(folder), []).append(folder)
        tools = groups.pop('', [])
        if group not in groups:
            group = ''
        title = group or f'Skills / {len(folders)}'
        toggle = ''
        if group:
            items = [(label(p), p) for p in sorted(groups[group], key=lambda p: p.name != 'sdlc-master-orchestrator')]
            if group == '06-deployment-and-infrastructure' and (ROOT/'common/devops.py').is_file():
                items.append(('Open agentic-devops catalog', None))
        elif groups and not flat:
            items = [(name, name) for name in sorted(groups)]
            items.extend((label(p), p) for p in tools)
            toggle = 'Tab All skills'
        else:
            items = [(label(p, (phase(p) + '  ') if phase(p) else ''), p) for p in folders]
            toggle = 'Tab Phases' if groups else ''
        view = (group, flat)
        field = group or ('all' if flat else 'root')
        def identifier(item):
            return item.name if isinstance(item, Path) else item or 'agentic-devops'
        if view not in positions:
            positions[view] = next((i for i, (_, item) in enumerate(items)
                                    if identifier(item) == state.data.get(field)), 0)
        cursor = min(positions[view], len(items)-1)
        try:
            with ui.screen():
                action = None
                while not action:
                    cursor, action = choose(items, cursor, title, bool(group or flat), toggle)
            positions[view] = cursor
            if action == 'exit':
                if not group and not flat:
                    return
                group, flat = '', False
            elif action == 'toggle':
                flat = not flat
            elif action == 'guide':
                selected = items[cursor][1]
                if isinstance(selected, Path):
                    walkthrough(selected)
                else:
                    print('Open a phase first, then highlight a skill.')
            elif action == 'ai':
                selected = items[cursor][1]
                product_help(identifier(selected), selected if isinstance(selected, Path) else None)
            elif action == 'logs':
                ui.view_logs([p.name for p in groups.get(group, folders)])
            else:
                selected = items[cursor][1]
                state.remember(field, identifier(selected))
                if selected is None:
                    from devops import open_devops
                    open_devops()
                elif isinstance(selected, str):
                    group = selected
                else:
                    open_skill(selected)
        except (ui.Jump, KeyboardInterrupt):
            continue
        except OSError as error:
            print('Unable to open selection.', error.strerror)


if __name__ == '__main__':
    try:
        main()
    except EOFError:
        pass
