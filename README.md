# Agentic SDLC Skill Pack — Copilot / Codex / Claude
<!-- Version: 1.0.0 | License: GPL-3.0-only | Author: Nasim Kabiliravi <kabiliravi@gmail.com> | Website: https://kabiliravi.com | LinkedIn: https://www.linkedin.com/in/nasim-kabi-liravi/ -->

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

[Browse illustrated workflows](#illustrated-skill-catalog) | [Enterprise AI and RAG lab](docs/README.md)

This is a **reusable, project-configurable agent skill library**, not precomputed plans, real cloud quotes, deployed systems or preconfigured live integrations. Each independently invokable skill is a Markdown `SKILL.md` with YAML frontmatter. Source and output contracts live in `config/` and `schemas/`.

## Guided review and run history

In skills using the shared Python action menu, use these controls after selecting the target.

At the action menu press **7** to review an action. Choose **H** for help,
**B** to back out or **C** to continue with the usual checks and approvals.
**8** lists recorded actions and **9** opens the latest. **Z** opens session logs.
A selection records intent. Verify the outcome before repeating a change.

Receipts live in the skill's temporary log directory under `runs` on the
executing host. They can expire. They contain the action key, fixed events
and, where available, declared prerequisites and their status. They omit raw
command output and user input. Use the service's own history for authoritative
results. In plain mode enter a run number or press Enter to leave the list.

The creator wizard uses 7, 8 and 9. Generated starters use G, I and L for guided checks and their prerequisite logs.

In a full terminal, press **A** in the viewer to prepare an AI draft with the
path and evidence. Use **/sources** to add text files or public HTTPS sources.
Review the request with **Ctrl+O**, then **E** to edit or **S** to send.
**F8** copies loaded text and **F9** copies the path when available.
Scroll up during streaming, use **End** to follow again and **Esc** to review
cancellation. Check the displayed Markdown path under `~/.config/skill-cli/reports`
on the executing host. **Save As** creates another copy.

## SSH sign-in and Tab completion

Use **S** (or **U**) for Linux with python3 and **W** for Windows with python.
Both require Python 3.10+ and an interactive SSH terminal. **K** (Linux) and
**V** (Windows) select an explicit private key. Each uses one SSH process for
hostname verification, transfer and execution. SSH password saving is optional on previously verified direct hosts. Use **B** for bootstrap or compatibility when Python is unavailable.
That option may open multiple connections. An SSH agent can avoid repeated prompts.
The native Python installer has its own connection flow.

SSH displays the detected hostname and stages the skill automatically after login.
Verify the SSH destination and host key before connecting. For ordinary saved
defaults, Enter accepts the default. The shared editor also offers Tab for
supported confirmation phrases. Passwords and tokens have no completion.
A server sudo prompt authorizes local administration separately from SSH.

## Terminal coding assistant

The CLI skills share an AI assistant. [Troubleshoot a Jenkins Docker build with the AI assistant](docs/jenkins-ai-repair/README.md) shows how to review a failed build, approve a proposed change and verify the result.

Submit `/agent` in AI chat for reviewed workspace actions, or run `assistant --help` from a configured terminal. See the [setup, provider, safety and resume guide](.agents/skills/common/README.md#terminal-coding-assistant).

## Licensing and commercial options

Copyright © 2026 Nasim Kabiliravi for his original material. The community edition uses the [GNU General Public License version 3 only](LICENSE) (`GPL-3.0-only`). Earlier releases retain their original grants. Other authors retain their rights.

Nasim Kabiliravi, acting as an individual, welcomes [commercial licensing inquiries](COMMERCIAL-LICENSING.md) for components he is authorized to license separately. Commercial use under the GPL does not require payment.

Review [generated outputs](GENERATED-OUTPUTS.md), [contributions](CONTRIBUTING.md), [third-party notices](THIRD-PARTY-NOTICES.md), [trademarks](TRADEMARKS.md) and [licensing guide](legal/README.md).

## From review to issue

Open **02 → feedback-issue-management → L → I**. Use **F** for fresh feedback or **M** with [0000000001](issues/0000000001-shared-acceptance-baseline.md) or [0000000002](issues/0000000002-incremental-adoption-profiles.md). Review the draft and target before publication. [Tracker setup and editor commands](.agents/skills/02-planning-and-backlog/feedback-issue-management/README.md).

## Plan a new software product

Open **00-orchestration → agentic-software-product-builder → W**. Start with
`agentic-website-builder` or enter a different product. Select GitHub Projects,
feature and issue tracking, license, Copilot and Actions, or compare a custom stack.
[Wizard, costs and launch checklist](.agents/skills/00-orchestration/agentic-software-product-builder/README.md)
· [GitHub administration](https://github.com/kabiliravi/agentic-devops/tree/main/.agents/skills/cicd/github#github-product-administration)

## Wiki publishing

Edit the READMEs here. The [wiki](https://github.com/kabiliravi/agentic-sdlc-skill-pack/wiki) is generated from these files.
See [publishing and local preview](docs/README.md#wiki-publishing) for setup and recovery.

## Context help

Press **?** on a highlighted skill, action or provider to open read-only help.
Use the arrows, Page Up/Down and **/** to search. **Q** or Esc returns without running the action.
In line mode use **?** followed by the shortcut, for example **?G** on the AI provider menu.
[API keys for all 12 options and menu controls](.agents/skills/common/README.md).

## Multiline editor

AI questions and diagnostic excerpts open a scrollable editor in an interactive terminal.
Type or paste text. Enter adds a line. **Ctrl+O** accepts the text into the current form.
**Ctrl+X** or Esc cancels. Confirm discarding modified text with **y** and Enter.
At the AI preview, type **EDIT** to revise the whole request. Only **SEND** transmits it.

| Task | Keys |
|---|---|
| Move | Arrows, Home, End, Page Up, Page Down, Ctrl+L for a line |
| Select | Ctrl+T to mark, then move, or Ctrl+A for all |
| Copy, cut, paste | Ctrl+Y, Ctrl+K, Ctrl+U using an in-memory clipboard |
| Find, find next, replace a match | Ctrl+W, Ctrl+N, Ctrl+backslash |
| Undo, redo, help | Ctrl+Z, Ctrl+R, Ctrl+G |

Without a selection, copy and cut apply to the current line. Use your terminal's paste shortcut
for external text. Keep secrets out of visible fields. Log viewing remains read-only.
The editor never writes a file or runs the buffer. Use the separate **DRAFT** prompt for
AI change proposals. In a plain terminal follow the line prompts. A single period ends
multiline input and `/cancel` abandons it when those instructions are displayed.

## Guided operations and AI

From the repository root run `bash .agents/skills/start.sh` or `.agents\skills\start.bat`.
Highlight a skill with the arrow keys and press **!** to follow its README one step at a time.
Open a phase first if the catalog groups skills. **O** opens the actual tool and returns to the
same step when you exit. **D** records your review and advances. **P** goes back and **N**
revisits an unlocked step. **Z** opens logs, **A** asks for help and **X** leaves the walkthrough.
Review marks live only for this walkthrough. They never execute a command or certify its result.

| Developer task | Controls | Code |
|---|---|---|
| Follow a procedure without a model | Highlight a skill, press **!** | [Catalog walkthrough](.agents/skills/common/catalog.py) |
| Diagnose a step with LangChain | **A**, provider, **H**, question, preview, **SEND** | [Provider invocation](.agents/skills/common/skill_ai.py) |
| Run guide retrieval with LangGraph | **@**, provider, **R**, question, **L** | [Retrieval graph](.agents/skills/common/enterprise_ai.py) |
| Propose a script improvement | **@**, provider, **C**, select a file, review, **SEND**, optional **DRAFT** | [Assistant](.agents/skills/common/skill_ai.py) |

[Trace a request from the menu to the model](docs/README.md#developer-execution-paths).

For Jenkins open **06-deployment-and-infrastructure**, choose the DevOps catalog, then open Jenkins and select **R** after connecting. This requires the linked DevOps checkout.

## Resume an interrupted CLI

The catalog highlights the last skill or phase. Select R in the target menu
to review the previous connection. S also offers the saved SSH host, port
and login. Press Enter to accept a default or type a replacement. F clears
the current target. Jenkins host suggestions have separate saved targets.

After connecting, R reopens the last action for review. F in the action
menu clears saved inputs on that machine. Settings live under
~/.local/state/skill-cli in the operating system account's home directory.
Remote actions are saved on the remote machine. Authentication, host
confirmation and change approvals are requested again. Interrupted writes
require reconciliation and temporary drafts must be previewed again.

## Interactive skills catalog

From this checkout in Git Bash run the following commands.

    cd /f/projects/agentic-sdlc-skill-pack/.agents/skills
    sh start.sh

From PowerShell run the batch launcher.

    Set-Location F:\projects\agentic-sdlc-skill-pack\.agents\skills
    .\start.bat

Use Python 3.10+ and a trusted checkout. The direct command is `python -B common/catalog.py`.
The main menu lists phases 00 through 07, followed by the two standalone tools.
Tab switches between the phase menu and the full skill list.

Choose **G** for **06-deployment-and-infrastructure**, then **D** to open the
agentic-devops catalog. Inside a local phase 06 skill, **B** opens the same
catalog. Press **X** in DevOps to return to the calling menu. Opening the
catalog runs no setup or deployment.

Keep the trusted agentic-devops checkout next to agentic-sdlc-skill-pack.
For another location, set AGENTIC_DEVOPS_ROOT to its absolute repository path
before starting the launcher.

Pick a letter or use arrows and Enter. Page Up and Page Down navigate longer
catalogs. X returns from a child or exits the parent. All 16 entries have
launchers. The parent discovers new SKILL.md files whenever a child exits.

### Prepare a project draft

Open requirements-business-analysis, choose L and use O to select an existing
project directory. D shows prerequisites and missing project files. G previews
a register from manual entries or `inputs/requirements.csv`. CSV headers appear
at the prompt. W and WRITE save the draft and a timestamped manifest. T verifies
output checksums. R repeats the last diagnostic or preview. F forgets the
current preview and saved action. P displays the complete workflow.

Drafts are written under `outputs/`. Existing files are preserved. Review
conflicts and choose a fresh workspace to compare alternatives. Missing inputs
appear in `outputs/cli-manifests/`. The terminal actions cover specific parts
of each workflow. Review the full guide for approvals and delivery requirements.

| Skill | Interactive action |
| --- | --- |
| agentic-software-product-builder | Plan an MVP, compare stack budgets and export GitHub work items |
| sdlc-master-orchestrator | Inventory source files, calculate checksums and prepare a gate register |
| requirements-business-analysis | Build a requirements CSV with sequential IDs |
| backlog-capability-epic-story | Build an XLSX hierarchy and export stories for tracker mapping |
| feedback-issue-management | Turn feedback into reviewed issues or prepare tracker CSVs |
| roadmap-gantt-budget | Calculate serial weekday dates, timeline bars and labor formulas in XLSX |
| architecture-detailed-design | Generate editable draw.io component nodes, edges and interface inventory |
| artifact-naming-standards | Build an XLSX name registry and flag collisions or length issues |
| application-code-unit-tests | Generate a Python decision table and unit tests from rules |
| repo-topology-bootstrap | Validate component assignments and prepare a repository creation plan |
| api-system-test-generator | Generate Python HTTPS status checks for supplied GET paths |
| cicd-pipeline-generator | Generate a test workflow and gate matrix for Jenkins, GitHub, GitLab or Azure |
| cloud-iac-generator | Prepare provider configuration for Terraform on AWS, Azure or GCP |
| apache-php-cgi-setup | Preview the Linux installer, optionally apply with explicit approval, verify configuration |
| artifact-publisher | Hash selected files and draft a publication manifest |
| interactive-cli-skill-creator | Create a portable CLI skill in a local Git checkout |
| skill-plugin-release | Preview and build a local verified ZIP using Git and PyYAML |

### SSH and dependency setup

The 14 phase skills offer local or SSH execution. Authoring and release use
a local Git checkout. S connects to Linux or Windows with OpenSSH, a verified
host key and an authorized login. SSH displays the hostname and stages files automatically. Select the project on that host. SSH transfers the skill code, instructions
and any bundled Apache installer. Project files and logs remain on the target.
Apache requires supported Linux. Review service downtime and recovery before
approving installation. After interruption inspect the staging archive, project
outputs and any ongoing package operations.

When relevant, the selector offers Docker, Java or Python setup. It checks
installed companion skills first. If agentic-devops is beside this checkout,
review its path before typing TRUST to open a companion CLI. A missing remote
Python runtime can use the companion bootstrap. Otherwise install Python 3.10+
on the target first.

### Read-only event logs

Z or Ctrl+G opens the latest timestamped event log. F lists files by skill.
N, C and M sort by name, creation and modification time. A and D select
ascending and descending order. Enter opens a file. Arrows scroll vertically
and horizontally. Page Up/Down, Home/End, / for search, Tab for next match
and Q or Escape for return work in an interactive terminal. Redirected output
uses a plain preview. Logs contain event codes in private temporary folders.

Shared code is under `.agents/skills/common`. Standalone copies stay with
each skill for individual exports and remote execution. Run the test suite
after updating either copy.

## Install

The source keeps its phase folders. The release flattens every skill, including deeply nested ones, into `skills/<name>/SKILL.md`. Extract the ZIP from build/ into a separate directory and follow INSTALL.md. Use Python 3.10+ from the extracted folder. Preview first, then repeat with --apply.

    python install.py codex "/path/to/project" --samples
    python install.py codex "/path/to/project" --samples --apply

Choose codex, claude, antigravity, copilot or all. The optional --samples flag includes reviewed example configuration, schemas and onboarding material. Work from your project root after installation.

## Author and release

- [Interactive CLI skill creator](.agents/skills/interactive-cli-skill-creator/SKILL.md) turns a brief into a skill with the help of your coding agent. Try “Use interactive-cli-skill-creator in this clone to build a read-only Git branch viewer with filtering and tests.” The wizard creates a [portable starter](.agents/skills/interactive-cli-skill-creator/README.md#what-a-new-cli-includes) with guided checks, run history, log-to-assistant drafts, streaming reports, offline tests and a parent launcher. Run the skills root start.sh or start.bat to open the catalog. Generated frameworks support local or Linux/Windows SSH targets. Declare docker, java or python as required tools for the corresponding setup shortcuts.
- [Skill plugin release](.agents/skills/skill-plugin-release/SKILL.md) works on other local Git skill repositories too. Ask “Create a new local skill pack release for this checkout.” A release is local until you explicitly publish it.

From the repository root, use Git and Python 3.10+ with PyYAML installed in your environment. Run the following commands individually. Choose a fresh version for each build.

    python -m pip install PyYAML
    python .agents/skills/interactive-cli-skill-creator/scripts/create.py
    python -m unittest discover -s tests
    python .agents/skills/skill-plugin-release/scripts/release.py --version 1.1.0
    python .agents/skills/skill-plugin-release/scripts/release.py --version 1.1.0 --apply

Review untracked skill files before building. The builder includes nonignored working files under skill leaves. It excludes repository outputs and uses skill-samples.json for approved templates with LF-normalized hashes. Review changes before updating those hashes. Build archives are ignored by Git.

## Set up

1. Edit `config/project.yaml` and `config/enterprise-standards.yaml` for project, SOW, roles/rates, stack, geography, cloud, ALM platform, test and CI engine.
2. Put source artifacts in `inputs/requirements`, `inputs/business-analysis`, `inputs/architecture`, `inputs/security`, `inputs/design`, `inputs/nfr` (empty directories are not included in ZIP; create as necessary).
3. Invoke individual skill by name (examples in `examples/START-HERE.md`) or orchestrator. Agent skill discovery varies; explicitly refer to named skill if needed.
4. Verify spreadsheets are real `.xlsx` with formulas and validation, and diagrams are editable `.drawio` XML; a Markdown skill itself **instructs** a capable agent to generate these files—it cannot guarantee tools are installed.
5. Review gates and the diff report. External writes, cost-incurring actions and production changes require explicit approvals.

## Inventory (grouped by SDLC phase)

The two authoring skills live directly under .agents/skills/. Phase skills typically live under `.agents/skills/<phase>/<skill-name>/SKILL.md`.

| Phase folder | Skill | Primary outputs |
| --- | --- | --- |
| `00-orchestration` | `agentic-software-product-builder` | MVP wizard, stack estimates and GitHub handoff |
| `00-orchestration` | `sdlc-master-orchestrator` | unified gated workflow and release/hypercare evidence |
| `01-requirements-analysis` | `requirements-business-analysis` | requirements, business rules, NFR matrix |
| `02-planning-and-backlog` | `roadmap-gantt-budget` | `project-plan.xlsx`, milestone Gantt, resource loading, budget |
| `02-planning-and-backlog` | `backlog-capability-epic-story` | `product-backlog.xlsx` capability/epic/story breakdown |
| `02-planning-and-backlog` | `feedback-issue-management` | Feedback analysis, issue creation and backlog import previews |
| `03-architecture-and-design` | `architecture-detailed-design` | `.drawio` editable diagrams and component Markdown specs |
| `03-architecture-and-design` | `artifact-naming-standards` | `naming-conventions.xlsx` with naming constraints and registry |
| `04-development` | `repo-topology-bootstrap` | GitHub/GitLab/ADO repo topology, templates and creation plan |
| `04-development` | `application-code-unit-tests` | deployable app sources + unit/component tests |
| `05-testing` | `api-system-test-generator` | stack-selectable API system tests |
| `06-deployment-and-infrastructure` | `cloud-iac-generator` | GCP/AWS/Azure modular IaC and safe plan preview |
| `06-deployment-and-infrastructure` | `cicd-pipeline-generator` | Jenkins/GitHub/GitLab/ADO CI/CD with gates |
| `06-deployment-and-infrastructure/webserver/apache` | `apache-php-cgi-setup` | Apache configuration, PHP CGI and verification |
| `07-documentation-and-publishing` | `artifact-publisher` | Confluence/Wiki/SharePoint/OneDrive selective upload manifest |

## Boundary and assumptions

The user controls access and approvals. ALM issue hierarchies, providers' resource restrictions, prices, APIs, regions and security requirements must be validated for the actual project. If tools, credentials or prices are absent, produce offline scaffolds/imports and flag the gaps. The skills intentionally do not embed credentials or assume real API integrations.

## Current primary references

- <https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills>
- <https://developers.openai.com/api/docs/guides/tools-skills>
- <https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview>

## Encrypted login

After a successful supported login, type SAVE to remember the account and token
for that service and target. Press Enter to skip. On later logins, choose U
(or Enter) to reuse, N to replace after verification, O for one session, or
F then FORGET to delete the local copy. Clearing resume data is separate.
For Git checkout tokens, Jenkins verifies credential creation. Run a checkout
to confirm repository access.

The CLI stores encrypted records under ~/.local/state/skill-cli-vault using
Windows user DPAPI or Linux systemd-creds --user. Without a working backend
it cannot save. Set SKILL_NO_VAULT=1 for one-time entry. Only save on trusted
accounts, since processes running as that user can decrypt records.
Verify the endpoint before reuse, especially when forwarding a local port.
Remote Jenkins API login requires explicit HTTP approval each session before vault
access. SAVE remembers the login for that exact URL. Local encryption leaves the
network connection exposed. Prefer HTTPS or a verified SSH tunnel.
The OS manages key protection. No application key pair or token belongs in Git.
Sudo, provisioning passwords and external CLI logins remain separate.

## SSH login keys

In the shared target menu choose S for Linux or W for Windows. Use K or V respectively to select an existing local
login key, including one in a subdirectory. The CLI passes the path to OpenSSH
for this connection and asks again on resume. Keep repository deploy keys separate.

## Optional LangChain assistant

Press @ in the catalog or a skill menu. Use /ai at a nonsecret shared UI text
prompt. For direct use run python scripts/skill_ai.py inside the skill directory.
Normal workflows require no provider packages or AI credentials.

1. Choose O OpenAI, C Claude, G Gemini, Q Groq, H GitHub Copilot, A Google Antigravity,
   Z Azure OpenAI, F Microsoft Foundry, V Vertex express, L local, T CrewAI or M AutoGen. Use an API account with model access. Select a model ID available
   to you. Copilot needs a fine-grained token with Copilot Requests permission
   and the Copilot runtime. Antigravity uses a Gemini API key. SDK support varies
   by platform. Use Python 3.12 for the widest compatibility.
2. If dependencies are missing, INSTALL uses pip and an isolated provider
   environment under ~/.local/share/skill-cli-ai on the displayed host. Use a
   trusted workstation and a nonprivileged account. To run locally for an SSH
   target, open help before connecting. Enter a hidden API token when prompted.
   After a successful call SAVE offers encrypted reuse through the OS vault.
   U reuses, N replaces, O uses a one-time token and F forgets the saved entry.
3. H troubleshoots a typed question with optional pasted diagnostic lines.
   R retrieves relevant guide excerpts. C proposes a script change or skill customization. Choose a numbered file or
   skip it. Review the preview including any prior exchange. Redaction is best
   effort. Never send credentials, private data or proprietary code without permission.
   SEND approves a provider workflow. Agent teams can incur charges for multiple calls.
4. DRAFT saves a customization response as Markdown under ~/.local/share/skill-cli-ai/drafts.
   Review changes on a branch, test locally and revert the branch if needed.
   Suggestions do not execute commands or modify source files. X returns to the skill.
   To uninstall, remove only the provider environment you installed after verifying its
   path. Forget tokens separately in the provider prompt and revoke them at the issuer.

## Illustrated skill catalog

[Enterprise AI lab and interview map](docs/README.md) | [Editable platform diagrams](docs/diagrams/platform.drawio) | [Wiki navigation](https://github.com/kabiliravi/agentic-sdlc-skill-pack/wiki)

![Hybrid retrieval across this catalog](docs/diagrams/retrieval.png)

Open a guide to see its workflow, operator decisions and practice question. The wiki displays generated copies of these same guides. Each skill includes a PNG and its editable draw.io source.

| Category | Guide | Workflow |
| --- | --- | --- |
| 00-orchestration | [Plan a software MVP](.agents/skills/00-orchestration/agentic-software-product-builder/README.md) | [PNG](.agents/skills/00-orchestration/agentic-software-product-builder/assets/workflow.png) / [draw.io](.agents/skills/00-orchestration/agentic-software-product-builder/assets/workflow.drawio) |
| 00-orchestration | [Build a source manifest](.agents/skills/00-orchestration/sdlc-master-orchestrator/README.md) | [PNG](.agents/skills/00-orchestration/sdlc-master-orchestrator/assets/workflow.png) / [draw.io](.agents/skills/00-orchestration/sdlc-master-orchestrator/assets/workflow.drawio) |
| 01-requirements-analysis | [Requirements traceability](.agents/skills/01-requirements-analysis/requirements-business-analysis/README.md) | [PNG](.agents/skills/01-requirements-analysis/requirements-business-analysis/assets/workflow.png) / [draw.io](.agents/skills/01-requirements-analysis/requirements-business-analysis/assets/workflow.drawio) |
| 02-planning-and-backlog | [Backlog construction](.agents/skills/02-planning-and-backlog/backlog-capability-epic-story/README.md) | [PNG](.agents/skills/02-planning-and-backlog/backlog-capability-epic-story/assets/workflow.png) / [draw.io](.agents/skills/02-planning-and-backlog/backlog-capability-epic-story/assets/workflow.drawio) |
| 02-planning-and-backlog | [Feedback and issue management](.agents/skills/02-planning-and-backlog/feedback-issue-management/README.md) | [PNG](.agents/skills/02-planning-and-backlog/feedback-issue-management/assets/workflow.png) / [draw.io](.agents/skills/02-planning-and-backlog/feedback-issue-management/assets/workflow.drawio) |
| 02-planning-and-backlog | [Schedule and budget modeling](.agents/skills/02-planning-and-backlog/roadmap-gantt-budget/README.md) | [PNG](.agents/skills/02-planning-and-backlog/roadmap-gantt-budget/assets/workflow.png) / [draw.io](.agents/skills/02-planning-and-backlog/roadmap-gantt-budget/assets/workflow.drawio) |
| 03-architecture-and-design | [Component relationships](.agents/skills/03-architecture-and-design/architecture-detailed-design/README.md) | [PNG](.agents/skills/03-architecture-and-design/architecture-detailed-design/assets/workflow.png) / [draw.io](.agents/skills/03-architecture-and-design/architecture-detailed-design/assets/workflow.drawio) |
| 03-architecture-and-design | [Naming registry](.agents/skills/03-architecture-and-design/artifact-naming-standards/README.md) | [PNG](.agents/skills/03-architecture-and-design/artifact-naming-standards/assets/workflow.png) / [draw.io](.agents/skills/03-architecture-and-design/artifact-naming-standards/assets/workflow.drawio) |
| 04-development | [Decision rules and tests](.agents/skills/04-development/application-code-unit-tests/README.md) | [PNG](.agents/skills/04-development/application-code-unit-tests/assets/workflow.png) / [draw.io](.agents/skills/04-development/application-code-unit-tests/assets/workflow.drawio) |
| 04-development | [Repository topology](.agents/skills/04-development/repo-topology-bootstrap/README.md) | [PNG](.agents/skills/04-development/repo-topology-bootstrap/assets/workflow.png) / [draw.io](.agents/skills/04-development/repo-topology-bootstrap/assets/workflow.drawio) |
| 05-testing | [API contract test generation](.agents/skills/05-testing/api-system-test-generator/README.md) | [PNG](.agents/skills/05-testing/api-system-test-generator/assets/workflow.png) / [draw.io](.agents/skills/05-testing/api-system-test-generator/assets/workflow.drawio) |
| 06-deployment-and-infrastructure | [Pipeline generation](.agents/skills/06-deployment-and-infrastructure/cicd-pipeline-generator/README.md) | [PNG](.agents/skills/06-deployment-and-infrastructure/cicd-pipeline-generator/assets/workflow.png) / [draw.io](.agents/skills/06-deployment-and-infrastructure/cicd-pipeline-generator/assets/workflow.drawio) |
| 06-deployment-and-infrastructure | [Cloud IaC generation](.agents/skills/06-deployment-and-infrastructure/cloud-iac-generator/README.md) | [PNG](.agents/skills/06-deployment-and-infrastructure/cloud-iac-generator/assets/workflow.png) / [draw.io](.agents/skills/06-deployment-and-infrastructure/cloud-iac-generator/assets/workflow.drawio) |
| apache | [Apache CGI readiness](.agents/skills/06-deployment-and-infrastructure/webserver/apache/apache-php-cgi-setup/README.md) | [PNG](.agents/skills/06-deployment-and-infrastructure/webserver/apache/apache-php-cgi-setup/assets/workflow.png) / [draw.io](.agents/skills/06-deployment-and-infrastructure/webserver/apache/apache-php-cgi-setup/assets/workflow.drawio) |
| 07-documentation-and-publishing | [Artifact publication review](.agents/skills/07-documentation-and-publishing/artifact-publisher/README.md) | [PNG](.agents/skills/07-documentation-and-publishing/artifact-publisher/assets/workflow.png) / [draw.io](.agents/skills/07-documentation-and-publishing/artifact-publisher/assets/workflow.drawio) |
| skills | [Create a standalone skill](.agents/skills/interactive-cli-skill-creator/README.md) | [PNG](.agents/skills/interactive-cli-skill-creator/assets/workflow.png) / [draw.io](.agents/skills/interactive-cli-skill-creator/assets/workflow.drawio) |
| skills | [Package a skill catalog](.agents/skills/skill-plugin-release/README.md) | [PNG](.agents/skills/skill-plugin-release/assets/workflow.png) / [draw.io](.agents/skills/skill-plugin-release/assets/workflow.drawio) |

---

[GPL v3 only](LICENSE) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

## Connection progress

Interactive SSH launchers show progress while preparing the bundle, connecting,
uploading and waiting for the remote menu. Password and host-key prompts remain
under OpenSSH control. Slow operations show an animated indicator. Redirected
output stays quiet. Set SKILL_NO_SPINNER=1 to disable the indicator.

## Saved sign-in and expiration

The shared credential prompt displays the verified expiry date as
**Encrypted to YYYY-MM-DD**. Local reuse stops at the start of that day.
The default is one calendar month, with a maximum of one year. Choose **C**
for the calendar or enter YYYY-MM-DD. Expired or undated entries require
a fresh sign-in. **Unavailable** means the OS vault could not be opened.
Use the same OS account on the same machine where you saved the login.

Resume restores connection details. You still confirm the destination and approve changes.
Use the vault only with a trusted local OS account. Programs running as you can use
your saved credentials. Anyone with access to the same OS account can do so too.

### SSH on Linux and Windows targets

1. Choose the target and review the host, port and account. For a new host choose
   normal SSH first and compare the fingerprint with trusted inventory. Use normal SSH
   for aliases, proxies, MFA and keyboard-interactive prompts, or K/V for a login key.
2. For a known direct host, answer **Y** to save a password. Enter keeps normal SSH.
   The encrypted route uses Git for Windows OpenSSH in Program Files or /usr/bin/ssh,
   skips SSH configuration aliases and requires an existing trusted host key.
   Enter the password only at the hidden prompt. A temporary encrypted handoff to
   OpenSSH is removed when the session closes. A successful login is required to
   keep the new password. No password goes in a URL, command, log or target history.
3. Next time, Enter uses the saved login for that exact host, port and user across
   both skill collections. **O** uses normal SSH, **N** replaces, **F** removes
   that shared password and **X** cancels. **F** in target selection clears only
   the target preference. A sudo or provider MFA challenge can still appear.

### Choosing a date

**Enter** accepts one calendar month. **Y** chooses one calendar year, the maximum.
Type a future date as `YYYY-MM-DD` or choose **C** for the calendar. **P** and **N**
move by month. Enter a day number to select it. **B** goes back and **X** cancels
at the date prompt. Short months use the last valid day for presets.

Reuse stops at local midnight at the start of the selected date. Existing sessions
are unaffected. An expired entry or an older entry without a date requires a new
login. Replace or forget that entry. Local expiry does not revoke a password,
token or public key on its server. Set provider expiry separately and revoke lost
credentials there. An earlier provider deadline or revocation takes precedence.

### HTTPS, API and AI logins

After verification, type **SAVE** when offered to keep a token. Skip to use it
once. At the vault prompt, **U** reuses, **N** replaces after verification, **O**
uses one-time input and **F** forgets. The vault lives on the machine running the
login under `~/.local/state/skill-cli-vault`. It requires Windows user DPAPI or
Linux systemd-creds with user encryption. If unavailable, use normal SSH or
one-time sign-in. Never paste a password or token into AI, shell history or logs.

Cloud CLI sessions, Git Credential Manager accounts, SSH agent keys loaded elsewhere,
service provisioning passwords and server-side CI credentials keep their own lifetimes.
A successful connection check does not grant deployment or write permission.
