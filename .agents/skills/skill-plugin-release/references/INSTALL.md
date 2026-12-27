# Install a skill pack

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

Extract the ZIP into its own directory. Inspect the scripts and verify the archive against a trusted SHA-256 before running anything. From that directory use Python 3.10+ (python3 on Unix).

    python install.py codex "/path/to/project"
    python install.py codex "/path/to/project" --apply

Run python install.py without arguments for an interactive installation. Choose codex, antigravity, copilot, claude or all. Codex and Antigravity share .agents/skills. Claude Code uses .claude/skills and Copilot uses .github/skills. Use one location where clients share discovery to avoid duplicates. Add --samples to both commands for optional project templates. Review and customize templates before use. Reopen the project and ask for a skill by name. For example, ask for a read-only skill-plugin-release preview. Individual skills may require additional tools.

Alternatively load the extracted plugin folder directly with Claude Code using `claude --plugin-dir .`, or place the folder under .agents/plugins/<pack-name> for Antigravity. Use one installation method per client. Project installation copies skills and does not register a marketplace.

Keep the preview list. To upgrade, back up the old skill directories and move them outside discovery first. To undo, remove only unchanged files listed as added and restore backups. The installer checks bundled file hashes, skips identical files and stops on conflicts. Hashes inside an archive do not authenticate its publisher.

When the catalog is included, run sh start.sh or .\start.bat from the installed skills root. Keep common/ and the parent launchers alongside the skill folders. Include these paths when reviewing upgrades and backups.

[Guided operations, LangChain and LangGraph](../README.md#guided-operations-and-ai).

---

[LGPL v3 or later](../../../../LICENSE) · [Incorporated GPL v3 terms](../../../../COPYING)
