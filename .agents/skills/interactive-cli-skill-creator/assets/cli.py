"""Customize actions here. Keep review and execution separate."""
import platform
import shutil
import socket
from pathlib import Path
from ui import UI, Jump

NAME = Path(__file__).resolve().parents[1].name
TOOLS = __TOOLS__


def check(ui):
    print('Local host', socket.gethostname(), platform.system(), platform.machine())
    missing = []
    for tool in TOOLS:
        path = shutil.which(tool)
        print(tool, path or 'MISSING')
        if not path:
            missing.append(tool)
    ui.event('missing_tools' if missing else 'checked')
    return missing


def main():
    ui = UI(NAME)
    while True:
        try:
            actions = [('H','🔍','Check host and prerequisites'), ('P','📋','Review plan')]
            if ui.data.get('action') in ('P','H'):
                actions.append(('R','🔄','Resume ' + ui.data['action']))
            actions.append(('F','🧹','Forget defaults'))
            action = ui.menu(NAME, actions, root=True)
            if action == 'F':
                ui.data.clear()
                ui.state.unlink(missing_ok=True)
                continue
            if action == 'R':
                action = ui.data['action']
            ui.remember('action', action)
            if check(ui):
                print('Install the missing tools on this host and recheck.')
                continue
            if action == 'P':
                print((Path(__file__).resolve().parents[1] / 'references/plan.md').read_text('utf8'))
                ui.menu('Read-only review', [('B','↩','Return to actions')])
        except Jump:
            continue


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('\nStopped.')
