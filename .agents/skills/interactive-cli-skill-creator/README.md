# Create a standalone skill

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

![Create a standalone skill workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## What a new CLI includes

Create a throwaway skill in a Git checkout. From this creator folder, preview
the files first and use the same arguments with --apply after review.

```powershell
$target = 'F:\projects\example'
$options = @('--repo', $target, '--category', 'tooling', '--name', 'example-check', '--brief', 'Inspect prerequisites', '--tools', 'git')
python -B scripts/create.py @options
python -B scripts/create.py @options --apply
Set-Location "$target\.agents\skills\tooling\example-check"
python -B -m unittest discover -s scripts
.\start.ps1
```

Choose **L** for this machine. At the action menu use **G** and then **R**
to check prerequisites. **B** returns. Use **I** to pick a prior result or
**L** to open the latest. **Z** lists session events separately. Run logs
are temporary files under the executing user's skill log folder in `runs`.
The starter records declared tool names and status, so diagnostics can be
reviewed without storing command output. SSH runs use the remote filesystem.

In a full terminal, **A** in a log opens a draft with the selected path and
evidence. Use **/sources** to add reviewed file or HTTPS context. Press
**Ctrl+O** once, **E** to revise or **S** to send. Scroll up during streaming,
use **End** to follow again and **Esc** to review cancellation. Enter keeps
the request running. Check the path above the response for the saved Markdown
under `~/.config/skill-cli/reports`. Use **Save As** for a separate copy.
**F8** copies loaded text and **F9** copies a displayed path when available.

For a new service, keep the generated runtime and replace the check in
`scripts/cli.py`. Follow the [adapter checklist](references/interaction.md)
for remote history, masked logs and approval boundaries. Existing skills
are never regenerated in place. Compare with a fresh sibling before migrating.

## Guided review and run history

These keys apply to the creator wizard. Generated starters use G, I and L as described above.

At the action menu press **7** to review an action. Choose **H** for help,
**B** to back out or **C** to continue with the usual checks and approvals.
**8** lists recorded actions and **9** opens the latest. **Z** opens session logs.
A selection records intent. Verify the outcome before repeating a change.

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

Check the detected hostname against your inventory. **Tab** fills the displayed
value or completes a matching prefix. **Enter** confirms the filled value.
A blank hostname confirmation cancels before transfer. For ordinary saved
defaults, Enter accepts the default. The shared editor also offers Tab for
supported confirmation phrases. Passwords and tokens have no completion.
A server sudo prompt authorizes local administration separately from SSH.

## Terminal coding assistant

[Troubleshoot a Jenkins Docker build with the AI assistant](../../../docs/jenkins-ai-repair/README.md).

Submit `/agent` in AI chat for reviewed workspace actions, or run `assistant --help` from a configured terminal. See the [setup, provider, safety and resume guide](../common/README.md#terminal-coding-assistant).

## Save and resume assistant conversations

In the **@** editor press **F10**, release it, then press **A**. Choose **Save conversation** or **Load conversation**. Plain terminals accept /save and /load. Each save creates a new encrypted snapshot with the current mode, all three drafts, recent conversation and last reply. Use arrows, Page Up/Down and Enter to preview a saved chat. Q returns from preview. Choose L to replace your current drafts. Save them first if needed. Loading keeps the current skill and provider, sends nothing and never runs tools.

Both repositories share ~/.config/skill-cli/conversations under the same OS user. Names contain a UTC time and random suffix. Recent conversation is limited to 120,000 characters and follow-up previews use a shorter excerpt. Review sensitive text before saving. Redaction is best effort. Encryption uses Windows user DPAPI or Linux systemd-creds --user. If unavailable, saving stops. Tokens remain in the separate OS-bound vault, outside the picker and preferences.

## Remembered assistant and conversation

The first interactive selection saves provider, model ID, endpoint resource or local port and login mode alongside shortcut overrides in ~/.config/skill-cli/shortcuts.json. Tokens belong in the OS vault. Choose SAVE once for reuse across launches. A session-only token stays in memory. Authentication rejection prompts for login again. Network errors and quota limits preserve the selection. Restricted skills only reuse allowed providers.

The editor title shows the active provider and model. Use F10 then A for Conversation, Change provider or model, Manage login or New conversation. Press Ctrl+O once, then S to send or E to edit. Follow-ups reuse the current model and show recent reply text above your draft. Review the included excerpts before changing providers. Conversation text stays out of preferences. Plain mode supports /chat, /select, /login and /clear.

## Test OpenAI or Copilot access

In **@**, accept your draft with Ctrl+O. For OpenAI use an API key with an active API budget. For Copilot choose C to use the current Copilot CLI profile and its settings after signing in with /login in that CLI, or Enter for a saved or new token. Token mode keeps the profile isolated.

At the model picker choose **T**, select the model and type **TEST**. This sends only “Reply with OK.” and can incur charges. A successful response selects the model. Review the real request separately before SEND. If the request fails, R reopens provider selection with the same draft. A network block before authentication leaves token validity unknown.

## Troubleshoot from the editor

Press **@** to open the troubleshooting draft. It starts with supplied evidence or the latest available skill log excerpt, skipping empty starts. Jenkins prefers the latest filtered build summary. Check the job and build number, and remove sensitive details. Filters can miss secrets.

Use **F10 → A** or **Ctrl+] → A** to switch between troubleshooting, guide retrieval and script customization. Each keeps a separate draft during this session. **Run local test** lists the selected skill's Python unit tests. Review the file and command before RUN. Test code runs with your permissions and can affect files and services. Its output returns to the draft. No model-generated shell command runs automatically.

**Ctrl+O** reviews the request and provider choice. Only SEND transmits the preview. After a provider failure, press Enter to reopen your draft and try another model or provider. F4 rewrites text within the editor. In plain mode use /h, /r, /c or /test and a single dot to review.

A model list only verifies catalog access. For a billing error, check your API project credits. For temporary throttling, wait before retrying. For Copilot use a fine-grained token with Copilot Requests access and a Copilot-enabled account. Choose N to replace rejected saved credentials.

## Terminal menus and shortcuts

In the full-screen editor, log viewer, file picker and read-only guide, press F10 or Ctrl+] and then the bracketed menu letter. Alt or Option is optional. Use left/right to change menus, up/down to choose an action, Enter to run and Esc to close. Option must send an Escape prefix. F4 opens editor AI assistance.

Under Help choose Change shortcuts, select an action and choose an available function key or Alt letter from the list with Enter. Reset this view restores defaults. Both repositories share per-view overrides in ~/.config/skill-cli/shortcuts.json under your OS account. Only shortcut and nonsecret assistant preferences belong there. Read-only views keep editing disabled.

## AI in the multiline editor

Press **F4** to generate or refine a selection, or the entire buffer when nothing is selected. Plain terminals use **/ai**. Choose an enabled provider (OpenAI, Claude, Gemini, Antigravity, GitHub Copilot or Groq where permitted). Review the exact outbound content before SEND. Never share secrets or private feedback without consent. Close the suggestion with Q. R replaces, A appends, Enter discards. Ctrl+Z undoes and Ctrl+O accepts. Use UI.edit for multiline public text and hidden UI.ask for credentials.

## Walk through the task

1. Choose trusted checkout.
2. Set category and skill name.
3. Describe tools and purpose.
4. Preview shared files.
5. Approve scaffold generation.
6. Test menu and cancellation.

Implement domain logic after generation. Keep optional dependencies lazy and preserve approval prompts.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For interactive-cli-skill-creator, what evidence should I gather before I proceed from "Describe tools and purpose" to "Preview shared files"? How can I verify the result of "Test menu and cancellation"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

## Approvals and AI credentials

For GitHub product approvals such as `B owner/product`, press Tab to complete the
displayed command. Review the target before pressing Enter. A blank Enter cancels.
Use **C** to resume issue sync. The adapter matches existing titles, requests missing
links and checks the board again before reporting any unresolved issue URLs.

In **@** AI help, enter or reuse a token before selecting a model. Choose SAVE when offered after verification. Use U to reuse, N to replace, O for one session or F to forget.
Windows uses DPAPI and Linux uses systemd-creds under the current user.
If encryption fails, the new token stays in memory for this session only.
Copilot and GitHub CLI sign-in are separate. SEND approves the displayed prompt.

## Guided operations and AI

Highlight **interactive-cli-skill-creator** in the parent launcher and press **!**. Use **O** to
open the tool. After verifying a step, **D** marks it reviewed and advances. **P** goes back,
**N** revisits an unlocked step, **Z** shows logs and **X** closes the walkthrough.
The checklist is local and does not execute the step automatically.

- **LangChain** runs in [skill_ai.py](scripts/skill_ai.py) after you approve **SEND**.
  At step 3, ?Describe tools and purpose.?, try **A ? provider ? H** and ask what evidence would
  justify continuing. **C** includes a selected file for a proposed change. **DRAFT**
  saves the suggestion for review outside Git.
- **LangGraph** is optional. Choose **@ ? provider ? R**, ask how to verify
  ?Test menu and cancellation.?, then choose **L** at the retrieval prompt. The graph in
  [enterprise_ai.py](scripts/enterprise_ai.py) runs `retrieve ? rank_and_bound ? ground`.
  Enter uses the same steps without LangGraph. Check the cited guide before acting.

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

## Menu help

Highlight a row and press **?** to read its guide. Scroll with arrows or Page Up/Down,
search with **/** and return with **Q** or Esc. For [provider keys and menu controls](../common/README.md),
open **@**, highlight a provider and press **?** before signing in.

---

[GPL v3 only](../../../LICENSE) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

## Login expiry

When offered, **SAVE** keeps a verified API or AI login in the current user's
encrypted vault. Enter accepts one month, **Y** selects one year maximum,
**C** opens a calendar, or type **YYYY-MM-DD**. Local reuse ends at the start
of that date. Rotate or revoke credentials separately at the provider.

For a trusted direct SSH host, opt in with **Y** after confirming the account.
On return, Enter reuses the login, **O** uses normal SSH, **N** replaces it and
**F** at the password menu forgets it across skills. Use normal SSH for first
contact, aliases or MFA. Verify the host key separately.
