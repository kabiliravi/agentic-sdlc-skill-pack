"""Interactive entry for the existing local release builder."""
from pathlib import Path
import subprocess

from runtime import UI, Jump
from preflight import REQUIRED, discover
from release import build


def main():
    ui = UI('skill-plugin-release')
    project = next((p for p in Path(__file__).resolve().parents if (p/'.git').exists()), Path.cwd())
    while True:
        try:
            key = ui.workflow('Local skill release', [('B','>', 'Preview and build a verified ZIP'),
                          ('D','>', 'Check Git and PyYAML'), ('P','>', 'Read installation guide')])
            if key == 'D':
                ui.prerequisites(REQUIRED, discover())
                import yaml
                print('PyYAML', yaml.__version__)
            elif key == 'P':
                print((Path(__file__).resolve().parents[1]/'references/INSTALL.md').read_text('utf8'))
            else:
                repo = Path(ui.ask('Git checkout', field='repo', default=str(project))).expanduser().resolve(strict=True)
                name = ui.ask('Pack name', field='name', default=repo.name.lower().replace('_','-'))
                version = ui.ask('New version X.Y.Z', field='version')
                build(repo, name, version)
                ui.event('preview')
                if ui.ask('Review all files. Type BUILD to create only this local ZIP') == 'BUILD':
                    ui.event('build_pending')
                    build(repo, name, version, apply=True)
                    ui.event('verified')
        except Jump:
            continue
        except (ImportError, AttributeError):
            print('Install PyYAML in this Python environment.')
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            print('Check checkout, metadata, output version and permissions.', exc)
            ui.event('failed')


if __name__ == '__main__':
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print('Stopped. Verify the output directory.')
