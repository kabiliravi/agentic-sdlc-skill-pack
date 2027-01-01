---
name: repo-topology-bootstrap
description: Design and optionally create component repositories with centrally governed reusable IaC modules and code libraries.
---

# Repo Topology Bootstrap

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

<!--
Version: 1.0.0
License: GPL-3.0-only
Author: Nasim Kabiliravi <kabiliravi@gmail.com>
Website: https://kabiliravi.com
LinkedIn: https://www.linkedin.com/in/nasim-kabi-liravi/
-->
## Determine repo topology
Classify building blocks as independently deployable services/frontends/jobs, shared runtime libraries, API contracts, platform IaC modules, environment/live IaC, policy-as-code and tooling. One repo per deployable by default per user request; shared code separate only with clear ownership/versioning/reuse justification. Distinguish Terraform module source repos from environment state/live-stack repos.
## Repo design
For each define repo name, owner, stack, runtime, release cadence, consumers, interface/version policy (SemVer), private visibility, branch protection, CODEOWNERS, license/IP classification, SBOM/provenance, dependency bots, security scans, CI and deploy pipeline, support/runbook and environment strategy. Prevent tight coupling/circular dependencies; avoid placing secrets/state files in Git. Common libraries: API client, auth, errors, logging, tracing, UI design system; cloud-independent abstractions when sensible; do not centralize business domain logic merely to reduce duplication.
## Creation flow
Produce topology graph and `outputs/repositories.csv`; inspect existing repos, validate unique names, dry-run commands and compare before any create. On approval use supported GitHub/GitLab/ADO Git API or CLI with scoped credentials; configure default branches, access control, protections and templates; verify remote IDs/URLs. If unavailable produce reproducible shell scripts with `--dry-run` mindset rather than claim created.
## Artifacts
`outputs/repo-topology.md`, `outputs/repositories.csv`, `outputs/repo-scaffolds/<name>/` (README, `.gitignore`, `.editorconfig`, CODEOWNERS, threat model stub, ADR link, build manifest, tests skeleton), `outputs/repo-create-plan.md`, `outputs/repo-created.csv`. Keep reusable IaC module repos, `infra-live` env stacks and application repos distinct.


## Shared execution contract
1. Read `config/project.yaml`, `config/enterprise-standards.yaml`, `schemas/artifact-contract.md` and the provided source artifacts first. If a file is absent, log it in `outputs/assumptions-and-gaps.md`; never invent approved requirements, financial rates, vendor prices, connectivity, infrastructure inventory, security classification, or test results.
2. Read architecture and business documents including requirement register, use cases, BPMN/activity, state transitions, ERDs, sequences, HLD, security design, NFRs, service boundaries, and standards as applicable. Explicitly distinguish evidence, estimates, assumptions and decisions.
3. Use stable IDs and preserve lineage: REQ -> CAP -> EPIC -> STORY -> COMPONENT -> DESIGN -> CODE/TEST -> PIPELINE -> RELEASE. Write a machine-readable mapping plus a Markdown traceability report. Flag unlinked requirements and orphan work items.
4. Write deterministic, version-controlled artifacts under `outputs/` with an input manifest, date, version, approver and source references; avoid overriding hand-curated files unless instructed. Re-run idempotently and report diff.
5. Deliver an execution summary with generated files, quality-check results, assumptions, open risks and the next approval gate. Do not claim a connected system was updated until actual API/tool confirmation.
6. Enforce human approval before publishing, creating external projects/repos/work items, spending money, provisioning cloud resources, merging protected branches or deploying production. Dry-run by default. Minimize permissions, redact secrets and PII from outputs/logs.
7. Use platform tools/APIs only if available and authorized; otherwise generate importable files and a tested command plan. Do not fabricate live URLs, keys, cloud SKUs, issue IDs, or approval records.

## Interactive CLI

Run `sh start.sh` from this skill or `.\start.bat` on Windows. Choose L for this computer or S for a verified SSH session. Use O to select the project directory on that host. D checks inputs and tools. G previews the repository inventory and topology. Enter rows interactively or supply a project-relative CSV such as `inputs/repositories.csv` with headers `repository,component,owner,visibility`. W followed by WRITE saves new drafts under `outputs/`. T verifies the latest saved files. P shows the full workflow, including work requiring expert review or external integrations. Z opens read-only events and X returns. The CLI does not approve or publish drafts.

## Guided operation reference

[Follow the walkthrough and trace LangChain and LangGraph](README.md#guided-operations-and-ai). Use **!** on this skill in the parent launcher. Keep operational approvals separate from AI suggestions.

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
