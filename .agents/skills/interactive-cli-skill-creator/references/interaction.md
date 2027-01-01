# CLI acceptance checklist

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

## From local checks to a service adapter

1. Extend the generated scripts/cli.py. Pass a read-only callback to run_history.handle.
   Use record only for public check identifiers and fixed outcomes. Never feed it
   free text. G must review before running, including after resume. Test B and Esc.
2. For remote operations, add a paginated history source and direct ID lookup to
   both guided and main menus. Bind every fetch to the verified endpoint, resource
   and run ID. Keep local receipts distinct from authoritative remote history.
3. Fetch the selected run through completion. Mask secrets before writing or
   displaying lines. Retain causal errors, surrounding context and result.
   Label partial or truncated reads. For large logs offer bounded pages.
   Use runtime.ui.reader with path and an assistant callback accepting the cursor.
   Call skill_ai.log_session(slug, path, lines, cursor) with the same masked lines.
   Verify the attachment, source selection, editing and cancel without network calls.
4. Keep writes outside the read-only check callback. Show the exact change,
   require fresh approval, save a pending operation identifier and reconcile
   uncertain outcomes before retry. Verify independently and require a separate
   decision for rollback or another run. Test navigation after timeout.
5. Keep runtime dependencies in scripts/create.py runtime_files(). Exercise the
   detached copy, provider help, report location, copy shortcuts and Save As.
   Test with mock providers and temporary user directories.

## Navigation and recovery

- Provide start.bat, start.ps1 and start.sh plus a direct Python command. Detect OS and local hostname automatically. Use the existing terminal and degrade to plain text for redirected I/O. Show concise errors with cause, next step and a retry prompt.
- Use UI.workflow at the root and UI.menu for nested menus with emoji, aligned [letter] shortcuts and color. Put task actions first, then trace and API where applicable, logs, previous step, connected service, home and exit last. Use X for exit, Z or Ctrl+G for logs, Esc or Ctrl+K for back, Ctrl+O for service, Ctrl+U for home, Ctrl+R for API. Avoid digit shortcuts. Register ui.api and handle Jump at each level. Restore interrupted input after viewing logs. For redirected prompts support /back, /home, /logs, /service and /api.
- Use ui.ask with explicit safe field names scoped by target and action. Offer editable defaults and R to resume, F to clear. Persist only approved nonsecret values and step identifiers. Pass secret=True without a field or default. Allow validated SSH login names, host and port as editable private defaults scoped to the skill and Jenkins hint. Save each field before advancing. Reset the account when the endpoint changes. Keep authentication secrets and tokens out of resume data. Never persist SSH keys, approvals, raw responses or sensitive free text. Reauthenticate after reconnect. Mark writes pending before sending. After interruption reconcile remote state before offering a retry.
- Log only static event codes in a private temporary directory. Keep logs outside Git. If adding a repo-local fallback, ignore its exact path. Test viewer borders, scrollbar, arrows, page keys, horizontal scrolling, Tab for next hit, / for partial search, C for case, R for regex, separate line and match highlighting, invalid regex and return to caller. Logs are strictly read-only. Never offer deletion.
- Use the shared common/skill_ui.py, timestamped private log files and a single titled viewport. Z opens the newest log. F inside the viewer lists skill/file paths. N/C/M sort by name, creation or modification time. A/D select ascending or descending. Enter opens one file and Q or Esc returns. Use black text on cyan shortcut backgrounds and a distinct key strip.
- Keep the catalog dynamic. Discover SKILL.md recursively, run trusted child launchers as separate processes, show guides for other leaves and restore the selected parent row after exit. Preserve a standalone UI fallback for exports. When a dependency has a setup CLI, offer it explicitly on the correct host. Never auto-install dependencies or pass credentials between skills. Use concise sanitized tracing and no secret or raw request logging.

## Service workflows when applicable

- Ask existing self-hosted, managed or fresh installation first. Validate full URL and context path. Check identity and health with timeouts before authentication. Distinguish access denied, invalid host, missing resource and unavailable service. Explain manual token generation, scope, expiry and revocation. Prefer TLS or a verified tunnel. Warn before HTTP, require explicit session consent where permitted and never forward credentials across origins.
- Generate common/target.py and the standalone scripts/target.py. Keep target selection ahead of local discovery and approval prompts. Test cancellation, host overrides, failed SSH, hostname mismatch, Windows and Linux dispatch, bootstrap and cleanup. Never use the controller URL as an SSH command. Pass only its hostname as an editable hint.
- For remote setup use SSH with host key checking and detect remote OS. Allow OpenSSH to ask for fingerprint confirmation only on the first interactive OS probe. Reject changed keys, use strict checks for subsequent commands and restore Windows console modes even on SSH failure. Prompt for admin identity or sudo only for privileged operations. Explain optional key storage and never silently change login policy. Offer manual instructions for unsupported hosts.
- Inspect real job, repository or configuration requirements and compare with installed versions. Report missing, inactive, active and unknown separately. Offer all or selected installs, show scope and restart impact, recheck and verify. If detection is partial, offer a source scan and manual review. Test trusted executables with reviewed harmless arguments on the correct agent. Never run commands copied from logs or untrusted input.
- Show target, scope, impact, costs, backup, tested restoration and rollback limits before explicit confirmation of production or destructive writes. Use argument arrays, least privilege, bounded timeouts and no blind retries. Verify changes via readback. For builds distinguish queued, running and final results.
- Test cancellation at each prompt, stale sessions, unsupported OS, denied permission, offline mode, partial success, duplicate submissions, sanitization and no plaintext secret persistence. Include an end-to-end disposable example.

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

### Implement a service login

For each reusable password or API token, validate the trusted endpoint first.
Use a stable purpose and scope including the exact URL, tenant and repository.
Require secure transport by default. If the application explicitly supports
remote HTTP, require fresh session consent before accessing its exact-URL vault.
Warn that saved tokens are exposed in transit and never remember consent. Do not capture OS prompts, key material,
new installation passwords, approvals or one-time codes.

    from skill_vault import Vault
    vault = Vault("Service API login", [url, tenant, repo], ui.ask)
    account, token = vault.choose() or (
        ui.ask("Account"), ui.ask("API token", secret=True))
    client = authenticate_and_verify(url, account, token)
    vault.verified(account, token)

Make authentication raise on failure or anonymous access before verified runs.
Test failed replacement, scope isolation, forget and unavailable encryption.

## SSH identity selection

Exercise U for a single Linux connection. Confirm the host before sending
the archive, check cancellation and reject corrupt transfers. Keep S and K
available for compatibility. Use UI.ask with default for ordinary editable
values or suggest for explicit confirmation. Tab completes a prefix. Never
auto-submit, remember approvals or suggest secrets.

Keep S/K for Linux and W/V for Windows (normal SSH/explicit key). Use one SSH process for verification, upload and execution. Pass the selected file
with -i and IdentitiesOnly=yes throughout probes, transfers and execution. Re-prompt
for the path on resume. Never copy keys to default filenames or log key material.
Keep repository deploy keys separate. Bind each generated key to its repository and
credential ID. For shell Git use explicit identity selection or an approved scoped
SSH configuration. Preserve existing files and host verification. Check access with
git ls-remote after registration and test nested paths, cancellation and conflicts.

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


## Keyboard navigation

Use UI.workflow for the main menu and UI.menu for submenus. Use menu_key for custom lists.
Keep Up/Down, Enter, Home/End, Page Up/Page Down and direct shortcuts available.
Test arrow selection and shortcut selection on both the target selector and action menu.
Keep text entry, credentials and explicit confirmations separate from menu selection.
Verify the standalone scripts/ui.py matches common/skill_ui.py after generation.

[Guided operations, LangChain and LangGraph](../README.md#guided-operations-and-ai).

## Authoring a guided operation

Keep the numbered steps under `## Walk through the task` in the skill README.
The catalog reads them as text. **!** opens the walkthrough, **O** opens the actual
tool and **D** marks an operator review. Keep approvals in the tool. Bind automated
operations to an immutable receipt, verify the exact result, and replay only reads
when navigating backward. Pass filtered evidence to AI help with the evidence keyword.
Test timeout, cancellation, completed-step navigation and the SEND boundary.

For an example of passing a filtered build failure into a reviewed repair session, see [Troubleshoot a Jenkins Docker build with the AI assistant](../../../../docs/jenkins-ai-repair/README.md).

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

---

[GPL v3 only](../../../../LICENSE)

## Login expiry

When offered, **SAVE** keeps a verified API or AI login in the current user's
encrypted vault. Enter accepts one month, **Y** selects one year maximum,
**C** opens a calendar, or type **YYYY-MM-DD**. Local reuse ends at the start
of that date. Rotate or revoke credentials separately at the provider.

For a trusted direct SSH host, opt in with **Y** after confirming the account.
On return, Enter reuses the login, **O** uses normal SSH, **N** replaces it and
**F** at the password menu forgets it across skills. Use normal SSH for first
contact, aliases or MFA. Verify the host key separately.
