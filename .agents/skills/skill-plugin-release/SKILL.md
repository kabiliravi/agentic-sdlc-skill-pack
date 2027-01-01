---
name: skill-plugin-release
description: Build or preview a versioned local ZIP of skills in a cloned Git repository for Codex, Claude Code, Antigravity and GitHub Copilot CLI. Use for a new skill pack release or installer.
---

# Release a skill pack

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

1. Locate this skill's scripts relative to this file. Confirm the target checkout with git status and inspect tags, build archives and version policy. Use the requested X.Y.Z or suggest the next patch. Never replace an existing archive. Use Python 3.10+, Git and PyYAML (install PyYAML in a virtual environment if needed).
2. Run `python <skill>/scripts/release.py --repo "<checkout>" --version 1.2.3` with the selected version. Omit version for interactive review. Use --name for an invalid repository slug. Use --source skills to select a single tree if mirrors collide.
3. Inspect the preview, including untracked, nonignored working files. Review secrets, private data, licenses, referenced dependencies and nonportable links manually. The limited signature check cannot prove safety. Hidden files, caches, logs and generated output are excluded. Keep required files inside each skill. Optional skill-samples.json maps reviewed repository-relative template paths to lowercase SHA-256 digests. Never include live configuration.
4. For a requested local build repeat the preview command with --apply. Report the build/ ZIP and SHA-256. Do not push, tag, publish or install without a separate request.
5. Extract into a fresh temporary directory and test [installation](references/INSTALL.md) in disposable projects for all four clients. Count matching SKILL.md files and test the supplied scripts. Distinguish filesystem tests from actual client discovery. Roll back an unpublished build by removing only the new ZIP after confirmation. Follow the installer guide for rollback of installed copies.

## Interactive CLI

Run `sh start.sh` from this skill or `.\start.bat` on Windows. Choose D to check Git and PyYAML. B previews a local release and BUILD creates the reviewed archive. P opens installation guidance. The ZIP includes available parent launchers and shared runtime files. Use X to return.

## Guided operation reference

[Follow the walkthrough and trace LangChain and LangGraph](README.md#guided-operations-and-ai). Use **!** on this skill in the parent launcher. Keep operational approvals separate from AI suggestions.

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
