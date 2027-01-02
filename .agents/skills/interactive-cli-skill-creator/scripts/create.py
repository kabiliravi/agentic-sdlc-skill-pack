"""Scaffold a portable interactive CLI skill in an existing checkout."""
import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path
try:
    from runtime import Jump, UI
except ImportError:
    from ui import Jump, UI
from profiles import resolve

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


# Reviewed previous catalog/transport support the same launch API. Reuse them
# without editing the target checkout. Unknown local modifications still block.
COMPATIBLE = {
    'README.md': ('303391c9ac009f21d74fc1e0db3be709c4770f342c8612dfe78b8d4d72a25c13',),
    'skill_ai.py': ('5db8f45c7430acd60bc9ceb82d8cbbb055ca3d3113ed8be8e0e7da997efbeb97',),
    'text_editor.py': ('6144cab07772854c32aa5092e30a01923142b8d5c85aedd2e6a4826167fab700',),
    'catalog.py': ('ac5c2596ceeccb2ee1a32d221c349e8a81e4a10d14d529871514d25b9ad8c57d',
                   '5e61278107d1d814c49847ad42a3e14f5b628bd72e86d69ea3a56be1d2fe8132',
                   '0e090e1ccc3b961ea3da9018c29086dceb65c3ca1b80cf1c3610958259c17997',
                   '0650f3b1f2cedcd51056ce26b4ae8dec767487e879d483edcd1139033004e422',
                   '133542fd4825ce6e89e4b767d15720e46f542622d81c173ea38023baf75c920c',
                   '80edda529b2dc49ecf1c01b9f75fb93a587f855b727d2f737823e918ad3ffd84',
                   '7ec25496d69f22b0d9bc8e3e70903c92c74ecc1b17cc28eff101fc6fff334ac2',
                   'ef7ef1c6da710bfb1457a545ea7d307efe020d3f13e9421c7ff11f083092770e',
                   '4e6d6a12c9d16f88cb78fdd5151af4841d7800f1432b79d620fd4a8ebe76acaf'),
    'skill_ui.py': ('6ddc08811c580698fbcd7fc836a8f22998fdb4339e960fe6c9029f6e2627364d',
                   '6efe3293d95c1920166c2e475d4532c2809f6aac1b3ca5ef36a779678803bcd9',
                   '43d1464a64813ed386957b1bfb0f1b8fa79141ce9661be5978f17e16ed6ff915',
                   'f10c1fd7540e175ab612b1a29eeee9ca4c9c715e2e0315bdddf451c38783811f',),
    'target.py': ('4aa7ebf10723a648538ef039cf45e321776ceace599b85dd414440bbe6d4c02e',
                   'cc886c725a8212ad83adcb74913b028cf0902647c17191fb8e99d43cc8bad703',
                   'c3c263bbd68bbb768e8edb527490f13707bf0ceb4dccecb6e68c9965f2901616',
                   '0540358a9efd33fbf1c601dd440b8bedd907de92b38ff3520268ca7ff3033e1a',
                   '2c82e91db1463837f9812505aaa7348d46b13e639ea03bc17a4058bedabcc4df',
                   '3713abf5a089356ef144c04dc6e5ebcc87864a85df7781115cca755f690950dc',
                   'd7ed3a486ddfaae99399436097c864fed24de0cdacf67cdc26f7636fcaafde8d',
                  'c01aea8e29317827327746352bff630314beb5e6c0236bcf53e59ab86649239b',
                  '1df5b72d40274c696f179b174297d582c4916d29c4b4d65d64f2b45110a794ac',),
}


def runtime_files():
    """One dependency list for catalog installations and detached exports."""
    names = ('ui', 'text_editor', 'skill_vault', 'skill_progress', 'enterprise_ai', 'skill_ai',
             'assistant', 'ai_sources')
    files = {name+'.py': HERE/(name+'.py') for name in names}
    files['target.py'] = ASSETS/'target.py'
    for source in files.values():
        if not source.is_file() or source.resolve() != source:
            raise ValueError('Missing or linked runtime dependency: ' + source.name)
    return files


def shared_files(repo, root):
    parts = Path(root).parts
    parent = Path(repo).expanduser().resolve() / Path(*parts[:1 if parts[0] == 'skills' else 2])
    files = {parent/'common'/('skill_ui.py' if name == 'ui.py' else name): source
             for name, source in runtime_files().items()}
    files[parent/'common/catalog.py'] = ASSETS/'catalog.py'
    guide = HERE.parents[1]/'common/README.md'
    if guide.is_file() and guide.resolve() == guide:
        files[parent/'common/README.md'] = guide
    for ext in ('sh', 'bat', 'ps1'):
        files[parent/('start.' + ext)] = ASSETS/('parent.' + ext)
    for target, source in files.items():
        if target.resolve() != target or target.is_symlink():
            raise ValueError('Linked catalog path: ' + str(target))
        if target.exists():
            existing = target.read_text('utf8')
            if target.name == 'README.md' and existing.startswith(source.read_text('utf8').rsplit('\n---\n', 1)[0].rstrip() + '\n'):
                continue
            if hashlib.sha256(existing.encode()).hexdigest() in COMPATIBLE.get(target.name, ()):
                continue
            if existing != source.read_text('utf8'):
                raise ValueError('Catalog conflict. Review existing file before generation: ' + str(target))
        else:
            print('Add shared file', target)
    return files


def create(repo, name, brief, tools, root, apply=False):
    root, tools, optional = resolve(name, brief, tools, root)
    cluster = bool(re.search(r'cluster|replication|multi-node', name + ' ' + brief, re.I))
    dest = plan(repo, name, brief, tools, root)
    if 'common' in Path(root).parts or name == 'common':
        raise ValueError('The common folder is reserved for shared scripts')
    files = shared_files(repo, root)
    if not apply:
        return dest
    dest.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory(dir=dest.parent) as temp:
        stage = Path(temp) / name
        (stage / 'scripts').mkdir(parents=True)
        (stage / 'README.md').write_text(f"""# {name}

[Skill guide](SKILL.md) | [Plan](references/plan.md)

Highlight an action and press **?** for read-only help. In **@** use **?** on a provider for key setup. **Q** returns.

## Walk through the task

1. Confirm the intended host and access.
2. Choose the target on the launcher. U uses one SSH connection for Linux with python3 3.10+ and a terminal. Display the detected hostname automatically after SSH login.
3. Use H to discover prerequisites.
4. Inspect executable paths before using C to check versions.
5. Read the setup plan with P and review missing dependencies.
6. Verify results and recovery steps with the service owner.

## Guided operations and AI

Highlight this skill and press **!** in the parent launcher. **O** opens the tool,
**D** records a review, **P** goes back and **N** revisits unlocked steps.
## Run history and assistance

G reviews a read-only prerequisite check. Choose Run explicitly. I lists saved runs
and L opens the latest result. Z includes session events. Logs live in the target
user's temporary directory and can expire. Run IDs use UTC and a random suffix.
A in a run viewer prepares a question with the path and evidence. Review bounded
parts or add a file or HTTPS source in the assistant before sending.
F8 copies loaded text, F9 copies the path when available. Check clipboard privacy.
During streaming, scroll up to read and use End to follow again. Esc opens
cancellation with No selected. Responses are saved under ~/.config/skill-cli/reports
on the executing host. Use Save As for another copy. Check the path above the viewer.
Run python -B -m unittest discover -s scripts from the skill folder for offline tests.

## Save and resume assistant conversations

In the **@** editor press **F10**, release it, then press **A**. Choose **Save conversation** or **Load conversation**. Plain terminals accept /save and /load. Each save creates a new encrypted snapshot with the current mode, all three drafts, recent conversation and last reply. Use arrows, Page Up/Down and Enter to preview a saved chat. Q returns from preview. Choose L to replace your current drafts. Save them first if needed. Loading keeps the current skill and provider, sends nothing and never runs tools.

Both repositories share ~/.config/skill-cli/conversations under the same OS user. Names contain a UTC time and random suffix. Recent conversation is limited to 120,000 characters and follow-up previews use a shorter excerpt. Review sensitive text before saving. Redaction is best effort. Encryption uses Windows user DPAPI or Linux systemd-creds --user. If unavailable, saving stops. Tokens remain in the separate OS-bound vault, outside the picker and preferences.

## Remembered assistant and conversation

The first interactive selection saves provider, model ID, endpoint resource or local port and login mode alongside shortcut overrides in ~/.config/skill-cli/shortcuts.json. Tokens belong in the OS vault. Choose SAVE once for reuse across launches. A session-only token stays in memory. Authentication rejection prompts for login again. Network errors and quota limits preserve the selection. Restricted skills only reuse allowed providers.

The editor title shows the active provider and model. Use F10 then A for Conversation, Change provider or model, Manage login or New conversation. Press Ctrl+O once, then S to send or E to return to your draft. Follow-ups reuse the current model and show recent reply text above your draft. Review the included excerpts before changing providers. Conversation text stays out of preferences. Plain mode supports /chat, /select, /login and /clear.

## Test OpenAI or Copilot access

In **@**, accept your draft with Ctrl+O. For OpenAI use an API key with an active API budget. For Copilot choose C to use the current Copilot CLI profile and its settings after signing in with /login in that CLI, or Enter for a saved or new token. Token mode keeps the profile isolated.

At the model picker choose **T**, select the model and type **TEST**. This sends only “Reply with OK.” and can incur charges. A successful response selects the model. Review the real request separately before SEND. If the request fails, R reopens provider selection with the same draft. A network block before authentication leaves token validity unknown.

## Troubleshoot from the editor

Press **@** to open the troubleshooting draft. It starts with supplied evidence or the latest available skill log excerpt, skipping empty starts. Check the selected run, and remove sensitive details. Filters can miss secrets.

Use **F10 → A** or **Ctrl+] → A** to switch between troubleshooting, guide retrieval and script customization. Each keeps a separate draft during this session. **Run local test** lists the selected skill's Python unit tests. Review the file and command before RUN. Test code runs with your permissions and can affect files and services. Its output returns to the draft. No model-generated shell command runs automatically.

**Ctrl+O** reviews the request and provider choice. Only SEND transmits the preview. After a provider failure, press Enter to reopen your draft and try another model or provider. F4 rewrites text within the editor. In plain mode use /h, /r, /c or /test and a single dot to review.

A model list only verifies catalog access. For a billing error, check your API project credits. For temporary throttling, wait before retrying. For Copilot use a fine-grained token with Copilot Requests access and a Copilot-enabled account. Choose N to replace rejected saved credentials.

## Terminal menus and shortcuts

In the full-screen editor, log viewer, file picker and read-only guide, press F10 or Ctrl+] and then the bracketed menu letter. Alt or Option is optional. Use left/right to change menus, up/down to choose an action, Enter to run and Esc to close. Option must send an Escape prefix. F4 opens editor AI assistance.

Under Help choose Change shortcuts, select an action and choose an available function key or Alt letter from the list with Enter. Reset this view restores defaults. Both repositories share per-view overrides in ~/.config/skill-cli/shortcuts.json under your OS account. Only shortcut and nonsecret assistant preferences belong there. Read-only views keep editing disabled.

Use **F4** in multiline editors to generate or refine text after SEND. Review and apply with R or A. Ctrl+Z undoes.
Use **A** then **H** for step-specific LangChain help in [skill_ai.py](scripts/skill_ai.py).
Use **R** and choose **L** after your question for the optional LangGraph retrieval workflow
in [enterprise_ai.py](scripts/enterprise_ai.py). Review evidence and the preview before **SEND**.
Use Enter for new lines, Ctrl+O to accept, Ctrl+X to cancel and Ctrl+G for editor help.
Use **C** in AI help for suggested changes. Review and test drafts independently.
""", encoding="utf8")
        (stage / 'references').mkdir()
        for filename, source in runtime_files().items():
            shutil.copyfile(source, stage/'scripts'/filename)
        for filename in ('runtime.py', 'run_history.py', 'test_starter.py'):
            shutil.copyfile(ASSETS/filename, stage/'scripts'/filename)
        for target, source in files.items():
            if target.name == 'README.md':
                shutil.copyfile(source, stage/'scripts/provider-help.md')
        probe = (ASSETS / 'preflight.py').read_text('utf8')
        probe = probe.replace('__TOOLS__', repr(tools)).replace('__OPTIONAL__', repr(optional))
        probe = probe.replace('__CLUSTER__', repr(cluster))
        compile(probe, 'preflight.py', 'exec')
        (stage / 'scripts/preflight.py').write_text(probe, encoding='utf8')
        source = (ASSETS / 'cli.py').read_text('utf8')
        compile(source, 'cli.py', 'exec')
        (stage / 'scripts/cli.py').write_text(source, encoding='utf8')
        review = ('# Setup review\n\n' + brief + '\n\nCheck native package state, versions, running services and existing data before changes.\n')
        if cluster:
            # The source page's attribution and repository links are not part of the generated plan.
            section = (ASSETS / 'cluster.md').read_text('utf8').rsplit('\n---\n', 1)[0]
            review += '\n'.join(line for line in section.splitlines() if not line.startswith('**Nasim Kabiliravi**'))
        (stage / 'references/plan.md').write_text(review + '\n', encoding='utf8')
        handoff = ('Choose D for Docker setup on the intended host.' if 'docker' in tools
                   and name != 'docker-setup' else '')
        desc = json.dumps('Use for this request in read-only planning mode. ' + brief, ensure_ascii=False)
        (stage / 'SKILL.md').write_text(f"""---
name: {name}
description: {desc}
---

# {name}

## When to use

Review local readiness for {name}.

## Prerequisites

Python 3.10+ and a trusted PATH.

## Inputs to gather

Confirm host, role, target version and intended changes.

## Steps

Review [the plan](references/plan.md) and run `python scripts/cli.py` from this skill with Python 3.10+.
Choose S for Linux SSH, W for Windows SSH (Python 3.10+), K or V for the respective login keys, B for compatibility, L for local or X to return. The detected hostname is displayed automatically.
R reviews the previous target and editable SSH defaults. F clears that target.
Choose Y for encrypted SSH reuse on a trusted direct host. Press Enter for one month,
Y for one year maximum, C for the calendar or type YYYY-MM-DD. The same expiration
options apply to saved service credentials. F in the password menu forgets the shared login.
Use ! in the parent launcher for the [walkthrough](README.md#guided-operations-and-ai).
Use @ for optional LangChain help, LangGraph retrieval, provider setup and customization drafts.
Review the exact prompt and type SEND to share it. Never send secrets or run suggestions blindly.
Inside the skill R resumes the last action and F clears saved inputs. Always renew approvals.
For service logins use the bundled skill_vault.Vault with the exact target. Call choose()
before hidden entry and verified() only after authenticated success. SAVE opts in.
U reuses, N replaces, O enters once and F forgets at the credential prompt.
Use OS-managed protection outside the repository. Never store tokens or encryption keys in Git.
Require HTTPS or a verified tunnel by default. For explicitly supported HTTP exceptions,
warn and obtain fresh session consent before accessing saved credentials. Never save approvals. Use the shared target for optional encrypted SSH reuse. Sudo remains separate.
Choose H to locate commands and package managers. Review executable paths before C checks
supported versions. G guides a check, I lists runs and L opens the latest result. A in the viewer prepares AI help. P shows the setup plan even when prerequisites are missing.
This starter performs no service changes. The parent menu discovers this directory
automatically. X returns to the caller. Z opens the latest read-only log and F lists files
inside the viewer. Use N, C or M to sort, A or D for direction and Q to return.
{handoff}

## Verification

Confirm the host and executable paths. Never paste secrets in the plan.

## Rollback

Use F to forget local preferences. Remove only this new folder to uninstall after backing up changes.

## Safety notes

Discovery alone cannot establish service health. Require approval before changes.
""", encoding='utf8')
        for ext in ('sh','ps1','bat'):
            launcher = stage / ('start.' + ext)
            launcher.write_bytes((ASSETS / launcher.name).read_bytes().replace(b'\r\n', b'\n'))
            if ext == 'sh':
                launcher.chmod(0o755)
        if dest.exists() or dest.is_symlink():
            raise FileExistsError(dest)
        for target, source in files.items():
            if not target.exists():
                target.parent.mkdir(parents=True, exist_ok=True)
                with target.open('x', encoding='utf8', newline='\n') as out:
                    out.write(source.read_text('utf8'))
                if target.suffix == '.sh':
                    target.chmod(0o755)
        stage.rename(dest)
    return dest


def wizard():
    ui = UI('interactive-cli-skill-creator')
    project = next((p for p in HERE.parents if (p/'.git').exists()), Path.cwd())
    fields = [('Local Git checkout','repo',str(project)), ('Category path or auto','category_root','auto'),
              ('Skill name','name',''), ('Public task description (no secrets)',None,''),
              ('Required executables, space separated','tools','')]
    while True:
        try:
            actions = [('N','+', 'New interactive skill'), ('D','>', 'Check Git and prerequisites'),
                       ('P','>', 'Read creation guidelines')]
            if 'step' in ui.data:
                actions.append(('R','>', 'Resume at ' + str(ui.data['step'])))
            action = ui.menu('CLI skill creator', actions + [('F','-', 'Forget defaults')], root=True)
            if action == 'D':
                from preflight import REQUIRED, discover
                ui.prerequisites(REQUIRED, discover())
                continue
            if action == 'P':
                print((HERE.parent/'SKILL.md').read_text('utf8'))
                continue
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
                        if key is None and sys.stdin.isatty():
                            values[i] = ' '.join(ui.edit(label, limit=850).splitlines())
                        else:
                            values[i] = ui.ask(label, key, default)
                        i += 1
                        continue
                    repo, root, name, brief, tools = values
                    args = repo, name, brief, tools.split(), root
                    create(*args)
                    if ui.ask('Type CREATE to add the skill and listed shared files') == 'CREATE':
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
    p.add_argument('--root', default='auto')
    p.add_argument('--category')
    p.add_argument('--name')
    p.add_argument('--brief')
    p.add_argument('--tools', nargs='*', default=[])
    p.add_argument('--apply', action='store_true')
    args = p.parse_args()
    if args.category:
        if args.root != 'auto' or not re.fullmatch('[a-z0-9]+(?:-[a-z0-9]+)*', args.category):
            p.error('Use a single lowercase category without --root')
        args.root = '.agents/skills/' + args.category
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
