# Agentic software product builder

**Nasim Kabiliravi** · Updated 2026-12-27 · [Email](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi) · [**Donate Now**](https://www.paypal.com/donate/?business=kabiliravi%40gmail.com)

Start a new product without rewriting the brief. From the SDLC checkout run
`bash .agents/skills/00-orchestration/agentic-software-product-builder/start.sh`
or open **00-orchestration → agentic-software-product-builder** in the catalog.
On Windows use the same folder's `start.bat`. Python 3.10+ is enough for planning.
The wizard runs on the current workstation. It never signs in or deploys while planning.

![Product planning and review workflow](assets/workflow.png)

[Edit the diagram](assets/workflow.drawio) · [Agent instructions](SKILL.md) · [Recovery](references/plan.md)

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

## Walk through the task

1. Press W and E. Accept agentic-website-builder or type a slug. Set your GitHub owner and first MVP project title. Edit the brief without secrets.
2. Choose visibility and review a license. The default private draft has no distribution decision.
3. Accept GitHub only or use Custom stack to compare services. Highlight a category to edit it. Select Done when finished.
4. Review features and issues independently. Each editor line becomes one work item. Disable either tracker in Services to skip it.
5. Set a budget and compare the monthly and whole-project allowances. Confirm free quotas and update rates.
6. Review the plan and type WRITE to export to a fresh local directory. Use G only after reviewing the saved snapshot.

## Finish repository setup after export

Already have product.json? Skip WRITE. Use **G** in the builder and type OPEN to start
the trusted DevOps adapter, or run this example from PowerShell or Git Bash.

```sh
python -B F:/projects/agentic-devops/.agents/skills/cicd/github/scripts/product_github.py F:/projects/agentic-website-builder --guided
```

1. **W** starts the guided launch. It calls GitHub through gh to check the account and repository.
   Use **H** to sign in if needed. Confirm **A owner/product** only for a new repository.
2. Type **LINK product** to initialize Git in the export folder and connect the default branch.
3. Review the generated .agents/skills launchers, product skill and scripts, MVP summary,
   Copilot instructions and automation. Enter accepts the proposed commit title.
   Ctrl+O accepts the body. Close the preview with Q. **PUSH owner/product** commits
   the reviewed files and pushes them to the default branch. Actions may run.
   The adapter compares the remote commit ID with the local one.
4. **B** creates or links the MVP Project. **C** separately publishes approved work item titles.
   The draft excludes raw planning files, budgets, titles and the private brief.
5. Use **T** after an interrupted push to verify or retry the draft. For offline work,
   **L** initializes Git and **O** generates local files. Return with **W** when connected.
   Review conflicting files or history before continuing. The adapter never force pushes.


## Controls and administration

Arrows and Enter or the displayed shortcuts select actions. **?** opens searchable help.
**Esc** backs out of an editor or submenu. **X** exits. Within W use E to edit,
P to go back, N to keep the current defaults and move forward, and B for administration.
Use **Ctrl+O** to accept multiline input. In a plain terminal end on a line containing
a single period. One-line prompts accept Enter for the displayed value.

- `Wizard` - W resumes at the saved step. R reopens the last resumable action. Neither repeats writes.
- `Name and scope` - I changes the product, owner, title and brief. NEW replaces the active defaults. Export the previous draft first.
- `License and access` - L offers MIT, Apache, GPL, LGPL, MPL, BSD, AGPL, undecided, proprietary EULA or custom terms. Review [license choices](https://choosealicense.com/licenses/). For EULA or custom, attach your approved terms separately. The wizard does not draft legal terms.
- `Choose services` - S edits individual decisions. Switching back to GitHub only resets incompatible services.
- `Plan work` - B edits the two work lists. Example titles are suggestions. The brief and titles stay in memory until export. Re-enter them after restarting.
- `Estimate cost` - C opens the calculator. A edits usage assumptions, B overrides a provider rate, C lists developer and price references, M calculates the monthly difference and total for each alternative, P previews the breakdown and N returns.
- `Review and export` - E shows proposed items, costs and gaps. WRITE creates a new folder beneath an existing private directory outside Git. Review MVP.md, backlog.csv, REVIEW.md and product.json. Use comparison.md and providers.csv for the budget discussion. Never include secrets.
- `GitHub administration` - G opens the companion [GitHub administrator](https://github.com/kabiliravi/agentic-devops/tree/main/.agents/skills/cicd/github). Keep checkouts together or set AGENTIC_DEVOPS_ROOT. Confirm OPEN only for trusted code. Re-export after edits.
- `Discover Git` - D checks tools. Install GitHub CLI and use gh auth login for GitHub.com before remote work.
- `Forget saved` - F clears current defaults and session text. Existing exports and remote objects remain.

## Continue into the SDLC

Select the exported product directory in the [master orchestrator](../sdlc-master-orchestrator/README.md).
Its G preview inventories the two Markdown files in inputs/ containing the proposed
scope and technology decisions. The files are unreviewed, and all approval gates
start pending. Confirm the requirements before creating a backlog baseline.
Review private project notes before sharing the folder. Only product.json goes
to the local DevOps administrator. Work item titles can become visible in GitHub.

## The first website builder MVP

Start with one private repository, one GitHub Project named **agentic-website-builder MVP 1**,
GitHub Issues for both feature and issue tracking, GitHub Actions and Copilot.
Choose one feature such as previewing a generated page at phone and desktop widths.
Add an issue for a reproducible failure, for example a navigation menu that clips at 320 pixels.
The DevOps administrator prefixes each title with [feature] or [issue] and links the issues
to the project. Use a title filter in Projects to separate the views.
These are regular issues with templates, not organization-level custom issue types.

**GitHub only** is a planning constraint. Language choices remain open. Releases are
downloadable artifacts, not hosting. [GitHub Pages limits](https://docs.github.com/en/pages/getting-started-with-github-pages/github-pages-limits)
matter for public static demos. A commercial site builder or server-side renderer needs
an appropriate runtime. Switch to Custom stack to model that separately.
Custom stacks export a plan and backlog only. Vendor references do not authorize or provision services.

## How to compare costs

USD planning worksheet, December 2026. Figures are example inputs you can replace,
not guaranteed prices, currencies, regional quotes or estimates of available free tier.
See [GitHub plans](https://github.com/pricing), [Copilot tiers](https://github.com/features/copilot/plans)
and [Actions pricing](https://docs.github.com/en/billing/reference/actions-runner-pricing).
Use the comparison viewer for the other service links. Check the actual invoice,
seat minimums and renewal prices. A developer reference may describe a manual process
or restricted API. Verify access before choosing a provider.

- A solo GitHub Free and Copilot Free draft with 1,000 eligible private Linux minutes has a modeled base of $0. This excludes hosting, storage, labor and excess AI requests.
- Three seats on GitHub Team and Copilot Pro with 4,000 private standard Linux minutes yield 3 × ($4 + $10) + 1,000 × $0.006 = $48/month. A three-month MVP plus 100 hours at $50 costs $5,144 under those assumptions.
- A custom example with local development ($15), Cloud Run QA ($15), Cloud Run production ($15), BrowserStack ($50), k6 ($50) and a $12 annual domain adds $146/month to a free toolchain. Replace each assumed allowance with a vendor quote.

An environment rate is per selected environment. A repeated subscription is counted
once. Included means no additional fixed allocation. Use Extra monthly USD for usage,
egress, taxes, add-ons, support, API calls and renewals outside this model.
For local hosts estimate power, internet, replacement and backup. For a VM include
disk and IP. For Kubernetes budget nodes, control plane and ingress. For serverless
use request count, execution time, memory, concurrency and minimum instances.
Choose managed browsers for cross-device coverage and managed load tests for
concurrent traffic. GitHub Actions alone supplies a runner, not those test suites.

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

**@** inside the builder limits AI help to **H GitHub Copilot**. Choose H for a
sanitized question or R for guide retrieval. Use only approved excerpts. Review
before SEND. The shared assistant offers LangChain integrations in other skills and
optional LangGraph retrieval. The product wizard itself runs locally without a model.
Copilot access and GitHub CLI repository permissions are separate.
See [provider help](../../common/README.md). No tokens belong in the plan.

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
