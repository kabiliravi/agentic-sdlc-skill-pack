---
name: agentic-software-product-builder
description: Plan a new software product, first MVP or delivery stack. Use for GitHub-only Copilot projects, independent feature and issue tracking, licensing, cost comparisons and reviewed handoff to DevOps.
---

# Agentic software product builder

**Nasim Kabiliravi** · Updated 2026-12-27 · [Email](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

Use this when asked to start another product like agentic-website-builder.
Reuse the GitHub-only MVP preset unless the user requests alternatives.
Read [the walkthrough](README.md#guided-operations-and-ai) and [recovery plan](references/plan.md).
Run `python -B scripts/cli.py` on a trusted workstation.

1. Confirm product slug, owner, MVP name, brief, visibility and license. Never assume public distribution rights.
2. Use GitHub Projects, GitHub Issues, Actions and Copilot only for the default profile. Keep features separate from bugs and tasks. No other model or fallback.
3. Review runtime, monitoring and deployment gaps. For alternative stacks compare the selected service rates, environments, quotas and API eligibility.
4. Summarize costs, limitations and acceptance criteria. Use WRITE only after preview. Verify files under the selected product directory. Never record credentials.
5. Offer the matching GitHub admin in agentic-devops. Check target, authentication and project scope. Require explicit approval per remote step. Confirm read-back and outstanding release gates.
6. Keep legal review, application implementation, deployment and acceptance separate. Inspect partial work before retrying. Use a fresh export directory to recover, never overwrite user data.

See [guided review and run history](README.md#guided-review-and-run-history) for action review, local evidence and AI assistance. Verify pending operations before retrying.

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
