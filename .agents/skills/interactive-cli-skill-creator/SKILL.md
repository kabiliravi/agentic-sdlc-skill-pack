---
name: interactive-cli-skill-creator
description: Turn a plain-language workflow into a complete portable agent skill with an interactive terminal CLI, safe scripts and tests in a local Git clone. Use when asked to create a skill like the Jenkins or VirtualBox CLI.
---

# Build a working interactive skill

1. Identify the local checkout and desired outcome. Inspect git status, repository instructions, skill conventions and examples. Ask only for missing decisions about target, inputs, authentication, permissions or irreversible effects. Convert the brief into actions with expected outcomes, preflight checks and error recovery. Avoid secrets in the brief.
2. Read the [CLI acceptance checklist](references/interaction.md). Resolve scripts from this skill directory. Use Python 3.10+ and run `python scripts/create.py` for the wizard. For automation preview with `python scripts/create.py --repo "<clone>" --name example-check --brief "Inspect local prerequisites" --tools git`. Match existing categories with --root skills/category when required. Repeat with --apply to create the requested new folder. Never overwrite unrelated work.
3. **Implement the requested domain actions now.** The script creates a safe scaffold. It cannot infer domain behavior alone. Edit the generated scripts/cli.py and references/plan.md, use the bundled UI, and replace starter wording in SKILL.md with actual usage, trigger, dependencies, verification and rollback. Keep instructions independent of the authoring machine. Add adapters and unit tests inside the leaf. Treat descriptions as data. Never execute a free-text brief.
4. Check current vendor documentation, mock external operations and run tests and launchers where available. Check interruption and repeat runs. Validate frontmatter and the repository rules. Report tested commands, limitations and Git Bash commands rooted at the target checkout. Do not publish or mutate live systems during development. For packaging invoke skill-plugin-release.
5. To undo generation, verify the new files are unchanged or backed up and obtain confirmation before removing only the new leaf. Never reset a checkout.
