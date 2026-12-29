"""Run the bundled Apache installer with a fresh preview and verification."""
import os
from pathlib import Path
import platform
import re
import shutil
import subprocess
import sys

from runtime import UI, Jump
from phase import REQUIRED, guide, discover
from target import select_target

FOLDER = Path(__file__).resolve().parents[1]


def review(ui):
    if platform.system() != 'Linux' or not shutil.which('bash'):
        print('Choose a supported Linux host with Bash via S.')
        return
    version = ui.ask('PHP version X.Y or latest', field='php_version', default='latest')
    if not re.fullmatch(r'latest|[0-9]+\.[0-9]+',version):
        print('Invalid version.')
        return
    extensions = ui.ask('Extensions', field='extensions', default='mbstring xml curl zip').split()
    if not extensions or not all(re.fullmatch('[a-z][a-z0-9-]*', ext) for ext in extensions):
        print('Only simple extension names are supported.')
        return
    args = ['bash', 'scripts/install-php-cgi.sh', '--php-version', version, '--extensions',' '.join(extensions)]
    if ui.ask('Include third-party repositories? Type REPOS or Enter for existing sources') != 'REPOS':
        args.append('--no-repo')
    subprocess.run(args, cwd=FOLDER, timeout=150, check=True)
    ui.event('preview')
    command = ([] if os.geteuid()==0 else ['sudo','--']) + args + ['--apply']
    print('Plan only on',platform.node(),*command)
    print('Package downloads, repository and handler changes and Apache restart can disrupt sites.')
    print('Review existing handlers and a tested backup. Package upgrades may require snapshot restore.')
    phrase = 'APPLY ' + platform.node()
    if not sys.stdin.isatty() or ui.ask('Type '+phrase+' to execute or Enter to cancel') != phrase:
        print('Cancelled.')
        return
    ui.remember('pending', True)
    ui.event('install_pending')
    subprocess.run(command, cwd=FOLDER, timeout=1800, check=True)
    ui.remember('pending', False)
    ui.event('verified')


def main():
    ui = UI(FOLDER.name)
    while True:
        try:
            menu = [
                ('D','>','Discover packages and prerequisites'), ('I','>','Preview installer and review changes'),
                ('T','>','Check Apache config and PHP CGI'), ('P','>','Read workflow and rollback')]
            if '--on-target' not in sys.argv:
                menu.append(('B','>', 'Browse agentic-devops'))
            key = ui.workflow('Apache PHP CGI / '+platform.node(), menu)
            if key == 'B':
                from devops import open_devops
                open_devops()
            elif key == 'P':
                guide(FOLDER)
            elif key == 'D':
                ui.prerequisites(REQUIRED, discover())
            elif key == 'I':
                if ui.data.get('pending'):
                    print('Inspect package state, running installers, handlers and service before retrying.')
                    if ui.ask('Type REVIEWED after reconciliation') == 'REVIEWED':
                        ui.remember('pending', False)
                    continue
                review(ui)
            elif platform.system() == 'Linux':
                apache = 'apache2ctl' if shutil.which('apache2ctl') else 'apachectl'
                subprocess.run([apache,'configtest'], timeout=30, check=True)
                subprocess.run(['php-cgi','-v'],timeout=30,check=True)
                ui.event('checked')
            else:
                print('Select Linux for Apache diagnostics.')
        except Jump:
            continue
        except (OSError, subprocess.SubprocessError):
            ui.event('failed')
            print('Check permissions, package sources and partial changes before retrying.')


if __name__ == '__main__':
    try:
        select_target(__file__, main)
    except (KeyboardInterrupt, EOFError):
        print('Stopped. Inspect any pending installation.')
