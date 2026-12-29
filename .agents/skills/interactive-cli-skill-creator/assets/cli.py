"""Customize actions here. Keep review and execution separate."""
from preflight import REQUIRED, discover, versions
from pathlib import Path
import run_history
from runtime import UI, Jump, open_setup

NAME = Path(__file__).resolve().parents[1].name
SETUP = {key: skill for key, skill, tools in (
    ('D', 'docker-setup', {'docker'}),
    ('J', 'java', {'java', 'javac', 'jar'}),
    ('Y', 'python', {'python', 'python3', 'pip', 'pip3'}))
    if NAME != skill and tools.intersection(REQUIRED)}



def check(ui):
    missing = discover()
    ui.event('missing_tools' if missing else 'checked')
    try:
        run_history.record(ui, 'prerequisites', [
            (tool, 'missing' if tool in missing else 'found') for tool in REQUIRED
        ] + [('python-runtime', 'missing' if 'Python 3.10+' in missing else 'found')])
    except OSError:
        print('Unable to save run log. Check the temporary directory.')
    return missing


def main():
    ui = UI(NAME)
    ui.custom_history = True
    while True:
        try:
            actions = [('H','🔍','Check host and prerequisites'), ('C','?', 'Check versions on trusted PATH'), ('P','📋','Review plan')]
            actions.extend(run_history.ACTIONS)
            actions.extend((key, '>', name + ' setup via SSH or locally') for key, name in SETUP.items())
            action = ui.workflow(NAME, actions)
            if run_history.handle(ui, action, 'Locate declared commands on PATH without executing them', check):
                continue
            if action in SETUP:
                open_setup(SETUP[action])
                continue
            if action == 'C':
                versions()
                ui.event('version_check')
                continue
            missing = check(ui)
            if missing and action == "H":
                print('Review the plan and host role before installing missing tools.')
                if 'docker' in missing and NAME != 'docker-setup':
                    print('Use D on the intended host to open Docker setup.')
                continue
            if action == 'P':
                print((Path(__file__).resolve().parents[1] / 'references/plan.md').read_text('utf8'))
                ui.menu('Read-only review', [('B','↩','Return to actions')])
        except Jump:
            continue


if __name__ == '__main__':
    try:
        from target import select_target
        select_target(__file__, main, SETUP, open_setup)
    except (KeyboardInterrupt, EOFError):
        print('\nStopped.')
