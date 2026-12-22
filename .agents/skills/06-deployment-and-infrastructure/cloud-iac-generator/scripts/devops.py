"""Open the trusted sibling DevOps catalog on the local workstation."""
import os
from pathlib import Path
import subprocess
import sys


def open_devops():
    skills = next((p for p in Path(__file__).resolve().parents if p.name == 'skills'), None)
    location = os.environ.get('AGENTIC_DEVOPS_ROOT')
    if not location and skills:
        repo = skills.parent
        if repo.name in ('.agents', '.claude', '.github'):
            repo = repo.parent
        location = repo.parent/'agentic-devops'
    script = Path(location or '')/'.agents/skills/common/catalog.py'
    try:
        if (not script.is_absolute() or not script.is_file() or script.resolve() != script
                or script.parents[1] == skills):
            print('DevOps catalog unavailable:', script)
            print('Set AGENTIC_DEVOPS_ROOT to the absolute path of your trusted agentic-devops checkout.')
        else:
            print('Opening', script, '| X returns to SDLC.', flush=True)
            result = subprocess.run([sys.executable, '-B', str(script)], cwd=script.parents[1],
                                    env=dict(os.environ, SKILL_RETURN_TO='sdlc'))
            if not result.returncode:
                return
            print('DevOps catalog exited with status', result.returncode)
    except OSError as error:
        print('Cannot open DevOps catalog:', error)
    if sys.stdin.isatty():
        input('Press Enter to return.')
