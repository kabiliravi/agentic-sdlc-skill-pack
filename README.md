# Agentic SDLC Skill Pack — Copilot / Codex / Claude
<!-- Version: 1.0.0 | License: GPL-3.0-only | Author: Nasim Kabiliravi <kabiliravi@gmail.com> | Website: http://kabiliravi.com | LinkedIn: https://www.linkedin.com/in/nasim-kabi-liravi/ -->

This is a **reusable, project-configurable agent skill library**, not precomputed plans, real cloud quotes, deployed systems or preconfigured live integrations. Each independently invokable skill is a Markdown `SKILL.md` with YAML frontmatter. Source and output contracts live in `config/` and `schemas/`.

## Install

The source keeps its phase folders. The release flattens every skill, including deeply nested ones, into skills/<name>/SKILL.md. Extract the ZIP from build/ into a separate directory and follow INSTALL.md. Use Python 3.10+ from the extracted folder. Preview first, then repeat with --apply.

    python install.py codex "/path/to/project" --samples
    python install.py codex "/path/to/project" --samples --apply

Choose codex, claude, antigravity, copilot or all. The optional --samples flag includes reviewed example configuration, schemas and onboarding material. Work from your project root after installation.

## Author and release

- [Interactive CLI skill creator](.agents/skills/interactive-cli-skill-creator/SKILL.md) turns a brief into a skill with the help of your coding agent. Try “Use interactive-cli-skill-creator in this clone to build a read-only Git branch viewer with filtering and tests.” The wizard creates the starter, shared read-only log viewer and parent launcher. Run the skills root start.sh or start.bat to open the catalog. Generated frameworks support local or Linux/Windows SSH targets. Declare docker, java or python as required tools for the corresponding setup shortcuts.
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
| `00-orchestration` | `sdlc-master-orchestrator` | unified gated workflow and release/hypercare evidence |
| `01-requirements-analysis` | `requirements-business-analysis` | requirements, business rules, NFR matrix |
| `02-planning-and-backlog` | `roadmap-gantt-budget` | `project-plan.xlsx`, milestone Gantt, resource loading, budget |
| `02-planning-and-backlog` | `backlog-capability-epic-story` | `product-backlog.xlsx` capability/epic/story breakdown |
| `02-planning-and-backlog` | `jira-ado-backlog-sync` | Jira/ADO import sheets, mapping, dry-run synchronization |
| `03-architecture-and-design` | `architecture-detailed-design` | `.drawio` editable diagrams and component Markdown specs |
| `03-architecture-and-design` | `artifact-naming-standards` | `naming-conventions.xlsx` with naming constraints and registry |
| `04-development` | `repo-topology-bootstrap` | GitHub/GitLab/ADO repo topology, templates and creation plan |
| `04-development` | `application-code-unit-tests` | deployable app sources + unit/component tests |
| `05-testing` | `api-system-test-generator` | stack-selectable API system tests |
| `06-deployment-and-infrastructure` | `cloud-iac-generator` | GCP/AWS/Azure modular IaC and safe plan preview |
| `06-deployment-and-infrastructure` | `cicd-pipeline-generator` | Jenkins/GitHub/GitLab/ADO CI/CD with gates |
| `07-documentation-and-publishing` | `artifact-publisher` | Confluence/Wiki/SharePoint/OneDrive selective upload manifest |

## Boundary and assumptions

The user controls access and approvals. ALM issue hierarchies, providers' resource restrictions, prices, APIs, regions and security requirements must be validated for the actual project. If tools, credentials or prices are absent, produce offline scaffolds/imports and flag the gaps. The skills intentionally do not embed credentials or assume real API integrations.

## Current primary references

- https://docs.github.com/en/copilot/how-tos/copilot-on-github/customize-copilot/customize-cloud-agent/add-skills
- https://developers.openai.com/api/docs/guides/tools-skills
- https://platform.claude.com/docs/en/agents-and-tools/agent-skills/overview
