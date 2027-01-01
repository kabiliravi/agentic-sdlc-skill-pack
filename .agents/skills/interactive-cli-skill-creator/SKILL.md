---
name: interactive-cli-skill-creator
description: Turn a plain-language workflow into a complete portable agent skill with an interactive terminal CLI, safe scripts and tests in a local Git clone. Use when asked to create a skill like the Jenkins or VirtualBox CLI.
---

# Build a working interactive skill

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

1. Identify the local checkout and desired outcome. Inspect git status, repository instructions, skill conventions and examples. Ask only for missing decisions about target, inputs, authentication, permissions or irreversible effects. Convert the brief into actions with expected outcomes, preflight checks and error recovery. Avoid secrets in the brief.
2. Read the [CLI acceptance checklist](references/interaction.md). Resolve scripts from this skill directory. Use Python 3.10+ and run `python scripts/create.py` for the wizard. For automation preview with `python scripts/create.py --repo "<clone>" --category tooling --name example-check --brief "Inspect local prerequisites" --tools git`. Match existing categories with --root skills/category when required. Preview also lists missing parent launchers and common scripts. Repeat with --apply to add those files and the new skill. Identical shared files are reused. Resolve conflicts with a reviewed diff and preserve unrelated work.
3. **Implement the requested domain actions now.** The script creates a safe scaffold. It cannot infer domain behavior alone. Edit the generated scripts/cli.py and references/plan.md, use the bundled UI, and replace starter wording in SKILL.md with actual usage, trigger, dependencies, verification and rollback. Keep instructions independent of the authoring machine. Add adapters and unit tests inside the leaf. Treat descriptions as data. Never execute a free-text brief.
4. Check current vendor documentation, mock external operations and run tests and launchers where available. Check interruption and repeat runs. Validate frontmatter and the repository rules. Report tested commands, limitations and Git Bash commands rooted at the target checkout. Do not publish or mutate live systems during development. For packaging invoke skill-plugin-release.
5. To undo generation, verify the new files are unchanged or backed up and obtain confirmation before removing only the new leaf. Never reset a checkout.

## Reuse the generated workflow

Keep G for a guided review, I for run history and L for the latest log, or
document equivalent nonconflicting keys. Adapt scripts/run_history.py and the
check callback in scripts/cli.py using the [acceptance checklist](references/interaction.md).
Retain the log-to-assistant path, source selection, streaming viewer and Markdown
reports. Test both the catalog and an isolated copy with no sibling common folder.
Run python -B -m unittest discover -s scripts in the leaf and add domain tests.

## Resume after interruption

Use the bundled target selector and UI.workflow for root actions. Save the
last action before dispatch. R reopens a review and F clears the current
defaults. Pass temporary export or write actions through transient so they
cannot resume without a fresh preview. Keep pending checks ahead of replay.
Use ui.ask with an explicit field for editable nonsecret settings. Scope them
by skill, project and action where needed. Save validated paths and identifiers
before the next prompt. Use OS user and machine protection outside Git. Never generate project encryption keys or persist transport approvals. Use the bundled skill_vault.Vault for optional encrypted logins as described in references/interaction.md. Never put passwords or tokens in resume data or logs. Never persist confirmations,
sensitive project text or raw command output. Preserve SSH host verification.
Test partial input, process restart, changed endpoints, reset and cancellation.

## Parent menu and logs

Run the skills root start.sh, start.bat or start.ps1 after generation. Verify the new CLI
opens and X returns to the parent. Use the shared runtime for new actions. Keep scripts/ui.py
and scripts/target.py as standalone copies for exports. Declare dependencies with
--tools docker java python to offer D, J and Y setup shortcuts as applicable.
Use the shared target selector for every generated framework. S connects over SSH
to Linux or Windows, L explicitly selects this machine and X cancels.
Preserve the Jenkins hostname suggestion, verify the actual target and never
fall back to a local installation after an SSH failure. Require known host keys.
Run discovery, installation and verification on the selected host. Test the
remote bundle with its scripts and plan. Explicitly review any extra files
before adding them to the transport. Keep secrets, state and logs out of uploads. Keep logs read-only and test the file picker and terminal restoration.
Retain common files when removing a leaf that shares them with other skills.

## Required setup behavior

- Treat a technology setup request as discovery, installation or configuration, and verification.
  Generate executable adapters for the requested operations. A checklist or PATH scan alone is incomplete.
- Extend scripts/preflight.py with supported OS, architecture, privileges, package sources, versions,
  existing installations outside PATH, configuration and service health. Distinguish missing,
  incompatible and unknown. Compare with actual project requirements and show the commands.
- Offer reuse and repair before installing. Preview package and dependency changes, scope,
  service impact and restoration. Require confirmation, record pending changes, reconcile failures,
  verify with a functional probe and test cancellation, repeat runs and partial failures.
- For multi-node tasks use [cluster checks](assets/cluster.md). Resolve the topology and hosts with
  the user before making changes. Implement role-specific remote discovery and verified orchestration.
  Never infer that one local installation satisfies a cluster request.
- Update the target README inventory and run its validator. Preserve existing skills and links.

## Interactive CLI

Run `sh start.sh` from this skill or `.\start.bat` on Windows. Choose N for the local checkout wizard, D for prerequisites or P for the creation guidelines. The wizard previews new files before CREATE. Use X to return to the catalog.

## SSH identity selection

Keep S/K for Linux and W/V for Windows (normal SSH/explicit key). Use one SSH process for verification, upload and execution. Pass the selected file
with -i and IdentitiesOnly=yes throughout probes, transfers and execution. Re-prompt
for the path on resume. Never copy keys to default filenames or log key material.
Keep repository deploy keys separate. Bind each generated key to its repository and
credential ID. For shell Git use explicit identity selection or an approved scoped
SSH configuration. Preserve existing files and host verification. Check access with
git ls-remote after registration and test nested paths, cancellation and conflicts.

## LangChain integration

Keep @ available in every interactive menu including special-purpose launchers.
Use the bundled skill_ai.help_session with a trusted skill slug. Follow the
provider, token, disclosure and review workflow in references/interaction.md.
Keep the dependency optional and test cancellation, masking and provider failures.
Never execute model responses, upload logs automatically or pass credentials in prompts.

## Enterprise guide delivery

Use the generated README as the only instructional wiki source. Add the six domain steps and one
review checkpoint to docs/workflows.json when working inside a platform catalog. Regenerate
the editable diagram and PNG, embed them in the README, and run the retrieval and wiki tests.
Keep R available for cited answers. Configure private providers and external integrations only
for an authorized target. Use offline checks during development.


## Keyboard navigation

Use UI.workflow for the main menu and UI.menu for submenus. Use menu_key for custom lists.
Keep Up/Down, Enter, Home/End, Page Up/Page Down and direct shortcuts available.
Test arrow selection and shortcut selection on both the target selector and action menu.
Keep text entry, credentials and explicit confirmations separate from menu selection.
Verify the standalone scripts/ui.py matches common/skill_ui.py after generation.

## Guided operation reference

[Follow the walkthrough and trace LangChain and LangGraph](README.md#guided-operations-and-ai). Use **!** on this skill in the parent launcher. Keep operational approvals separate from AI suggestions.

## Multiline entry

Use `ui.edit(title, initial='', limit=24000)` for visible multiline input. Catch Jump on cancellation.
Bundle scripts/text_editor.py and common/text_editor.py. Keep hidden credentials, approvals and
read-only log viewing separate. Ctrl+O returns text and Ctrl+X discards on confirmation.
Test paste, scrolling, cancellation, undo, redo and a fresh generated skill in isolation.

## Context help

Use menu_key or UI.menu for selectable actions. Highlight a row and press ? to open
the read-only viewer. Q or Esc must restore the selection without executing it.
Document each action in the skill README as a bullet with a backtick-quoted label,
a space, a dash and an explanation of inputs, effects and recovery. Longer matching
prefixes take precedence. Keep official credential links and instructions in
common/README.md. Test ? before authentication and during hidden token entry.

See [guided review and run history](README.md#guided-review-and-run-history) for action review, local evidence and AI assistance. Verify pending operations before retrying.

---

[GPL v3 only](../../../LICENSE)

## Login expiry

When offered, **SAVE** keeps a verified API or AI login in the current user's
encrypted vault. Enter accepts one month, **Y** selects one year maximum,
**C** opens a calendar, or type **YYYY-MM-DD**. Local reuse ends at the start
of that date. Rotate or revoke credentials separately at the provider.

For a trusted direct SSH host, opt in with **Y** after confirming the account.
On return, Enter reuses the login, **O** uses normal SSH, **N** replaces it and
**F** at the password menu forgets it across skills. Use normal SSH for first
contact, aliases or MFA. Verify the host key separately.
