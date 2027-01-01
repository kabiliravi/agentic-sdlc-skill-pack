# Feedback and issue management

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

![Tracker import preview workflow](assets/workflow.png)

[Editable draw.io source](assets/workflow.drawio) | [Skill instructions](SKILL.md)

## Guided review and run history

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

## Terminal coding assistant

[Troubleshoot a Jenkins Docker build with the AI assistant](../../../../docs/jenkins-ai-repair/README.md).

Submit `/agent` in AI chat for reviewed workspace actions, or run `assistant --help` from a configured terminal. See the [setup, provider, safety and resume guide](../../common/README.md#terminal-coding-assistant).

## Feedback to issue wizard

Choose **L** on your own machine, then **I**. Work stays in memory until you approve publication. Returning to the parent menu discards the session draft. No Markdown file is required.

1. **F** collects reviewer, source, multiline feedback and title. Preserve the original wording and confirm permission to attribute it. **M** instead reads a local Markdown file with a first-line H1 or a ten-digit ID from the SDLC pack's issues directory.
2. **A** asks an AI provider to assess the problem, distinguish evidence from assumptions and suggest implementation, diagrams and acceptance tests. Review the exact outbound text, type SEND, edit the result and type APPLY. Captured feedback remains separate from the analysis. Imported Markdown is fully editable, including quotes.
3. **N** edits the title. **E** edits the body. Press **F4** for AI on a selection or the entire buffer. Describe the change, choose the provider and model, then confirm SEND. Close the suggestion with Q. R replaces, A appends, Enter discards. Ctrl+Z undoes, Ctrl+O accepts. In plain mode use /ai and finish with a single dot. Never include secrets. Provider charges may apply.
4. **D** changes the destination. Default is GitHub Issues at [kabiliravi/agentic-sdlc-skill-pack](https://github.com/kabiliravi/agentic-sdlc-skill-pack/issues). **P** previews. **C** checks the destination and shows the final review. Only CREATE sends a write. GitHub Actions is separate from the Issues API.
5. Check the returned link or ID. GitHub checks open and closed titles across pages, skips exact matches and verifies the posted body. Other services verify the title after creation. Inspect existing items yourself on these services. After a timeout inspect the remote tracker before typing CHECKED. Never retry blindly. Correct or close an erroneous item in its tracker.

### Tracker connections

Use a trusted host with Python 3.10+. Grant read and create access only to the intended project. Use **gh auth login** for GitHub.com. Other tokens use hidden input with optional OS encryption after verification. Revoke credentials in the provider account when no longer needed. Check custom required fields and notifications before creating. Rendering of Markdown and Mermaid varies by tracker.

| Key | Official API | Destination and authentication |
|---|---|---|
| G | [GitHub Issues](https://docs.github.com/en/rest/issues/issues) | owner/repository, gh CLI with Issues read/write |
| L | [GitLab.com](https://docs.gitlab.com/api/issues/) | numeric project ID, API access token |
| J | [Jira Cloud](https://developer.atlassian.com/cloud/jira/platform/rest/v3/api-group-issues/) | site-slug/project-key/issue-type-ID, account email and site-compatible API token |
| D | [Azure Boards](https://learn.microsoft.com/en-us/rest/api/azure/devops/wit/work-items/create?view=azure-devops-rest-7.1) | organization/project/User Story, work items read/write PAT |
| N | [Linear](https://linear.app/developers/graphql) | team UUID and personal API key |
| A | [Asana](https://developers.asana.com/reference/createtask) | project GID and personal access token |
| C | [ClickUp](https://developer.clickup.com/reference/createtask) | list ID and personal token |
| T | [Trello](https://developer.atlassian.com/cloud/trello/rest/api-group-cards/) | list ID, API key and user token |
| O | [Zoho Projects US](https://projectsapi.zoho.com/api-docs/issues) | portal-ID/project-ID and OAuth access token |

This wizard creates individual issues, work items, cards or tasks. It does not mirror edits or delete items. Test with a sandbox project before production use.

```mermaid
flowchart TD
  F[Feedback or Markdown] --> E[Editable draft]
  E --> A{Request AI?}
  A -->|SEND| R[Review proposed text]
  R --> E
  A -->|Ready| P[Preview and choose tracker]
  P --> C{CREATE approved?}
  C -->|No| E
  C -->|Yes| T[Post once and read back]
  T --> V[Verify result or reconcile uncertainty]
```

## Walk through the task

For a CSV dry run choose **O** to select your project and **G** to preview. **W** and WRITE save local files. The diagram below the heading covers this CSV route.

1. Read outputs/stories.csv.
2. Choose Jira or Azure DevOps.
3. Validate unique external IDs.
4. Map work item fields.
5. Generate import CSV.
6. Reconcile against tracker.

This CSV route prepares a dry run. Review parent links and existing edits before importing.

## Practice with the assistant

Run the launcher from this directory. Use Git Bash on Windows or a Unix shell.

```bash
sh start.sh
```

Press **@**, choose a provider, then use **R** for an answer grounded in the skill guides. Ask this question and check the cited section before acting.

> For feedback-issue-management, what evidence should I gather before I proceed from "Validate unique external IDs" to "Map work item fields"? How can I verify the result of "Reconcile against tracker"?

Use **H** to diagnose a sanitized error or **C** to propose a change. Review the entire preview before **SEND**. Compare the recommendation to the source code and stop if the target, authority or evidence is unclear.

## Guided operations and AI

Highlight **feedback-issue-management** in the parent launcher and press **!**. Use **O** to
open the tool. After verifying a step, **D** marks it reviewed and advances. **P** goes back,
**N** revisits an unlocked step, **Z** shows logs and **X** closes the walkthrough.
The checklist is local and does not execute the step automatically.

- **LangChain** runs in [skill_ai.py](scripts/skill_ai.py) after you approve **SEND**.
  At step 3, ?Validate unique external IDs.?, try **A ? provider ? H** and ask what evidence would
  justify continuing. **C** includes a selected file for a proposed change. **DRAFT**
  saves the suggestion for review outside Git.
- **LangGraph** is optional. Choose **@ ? provider ? R**, ask how to verify
  ?Reconcile against tracker.?, then choose **L** at the retrieval prompt. The graph in
  [enterprise_ai.py](scripts/enterprise_ai.py) runs `retrieve ? rank_and_bound ? ground`.
  Enter uses the same steps without LangGraph. Check the cited guide before acting.

## Menu help

Highlight a row and press **?** to read its guide. Scroll with arrows or Page Up/Down,
search with **/** and return with **Q** or Esc. For [provider keys and menu controls](../../common/README.md),
open **@**, highlight a provider and press **?** before signing in.

---

[GPL v3 only](../../../../LICENSE) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

## Login expiry

When offered, **SAVE** keeps a verified API or AI login in the current user's
encrypted vault. Enter accepts one month, **Y** selects one year maximum,
**C** opens a calendar, or type **YYYY-MM-DD**. Local reuse ends at the start
of that date. Rotate or revoke credentials separately at the provider.

For a trusted direct SSH host, opt in with **Y** after confirming the account.
On return, Enter reuses the login, **O** uses normal SSH, **N** replaces it and
**F** at the password menu forgets it across skills. Use normal SSH for first
contact, aliases or MFA. Verify the host key separately.
