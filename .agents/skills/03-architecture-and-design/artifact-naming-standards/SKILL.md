---
name: artifact-naming-standards
description: Generate environment cloud platform code repo artifact and resource naming conventions and an XLSX naming registry.
---

# Artifact Naming Standards

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

<!--
Version: 1.0.0
License: GPL-3.0-only
Author: Nasim Kabiliravi <kabiliravi@gmail.com>
Website: https://kabiliravi.com
LinkedIn: https://www.linkedin.com/in/nasim-kabi-liravi/
-->
## Method
Ingest company conventions, cloud provider limits and enterprise resource inventory, project/business unit, region, environment, resource type, data sensitivity and uniqueness scope. Specify pattern tokens like `{org}-{product}-{component}-{env}-{region}-{resource}-{nn}`; apply provider-specific length, character-set and global uniqueness restrictions, e.g. storage buckets/accounts and DNS. Distinguish human-friendly logical names from immutable physical IDs and external object display names.
For each category establish pattern, examples, constraints, case, separator, uniqueness scope, ownership, tags/labels, exceptions and rename/migration rules. Cover capability/epic/story IDs, cloud resources, accounts/projects/subscriptions, repos, microservices, frontend/backend packages, DB schemas/tables, queues/topics, endpoints, secrets **names only**, observability metrics, pipelines, environments, branches, container images, artifacts, IaC modules and test suites.
## Outputs
`outputs/naming-conventions.xlsx`: tabs `Token_Dictionary`, `Patterns`, `Registry`, `Cloud_Constraints`, `Exceptions`, `Validation`, `Ownership`, `Examples`; also `outputs/naming-standard.md`, `outputs/naming-registry.csv`. Registry columns: `artifact_id,category,logical_name,physical_name,provider,environment,region,component_id,owner,pattern_id,validation_status`. Workbook must distinguish proposals from confirmed inventory, detect collisions and include validation checks. Do not claim cross-cloud uniqueness when unverified.


## Shared execution contract
1. Read `config/project.yaml`, `config/enterprise-standards.yaml`, `schemas/artifact-contract.md` and the provided source artifacts first. If a file is absent, log it in `outputs/assumptions-and-gaps.md`; never invent approved requirements, financial rates, vendor prices, connectivity, infrastructure inventory, security classification, or test results.
2. Read architecture and business documents including requirement register, use cases, BPMN/activity, state transitions, ERDs, sequences, HLD, security design, NFRs, service boundaries, and standards as applicable. Explicitly distinguish evidence, estimates, assumptions and decisions.
3. Use stable IDs and preserve lineage: REQ -> CAP -> EPIC -> STORY -> COMPONENT -> DESIGN -> CODE/TEST -> PIPELINE -> RELEASE. Write a machine-readable mapping plus a Markdown traceability report. Flag unlinked requirements and orphan work items.
4. Write deterministic, version-controlled artifacts under `outputs/` with an input manifest, date, version, approver and source references; avoid overriding hand-curated files unless instructed. Re-run idempotently and report diff.
5. Deliver an execution summary with generated files, quality-check results, assumptions, open risks and the next approval gate. Do not claim a connected system was updated until actual API/tool confirmation.
6. Enforce human approval before publishing, creating external projects/repos/work items, spending money, provisioning cloud resources, merging protected branches or deploying production. Dry-run by default. Minimize permissions, redact secrets and PII from outputs/logs.
7. Use platform tools/APIs only if available and authorized; otherwise generate importable files and a tested command plan. Do not fabricate live URLs, keys, cloud SKUs, issue IDs, or approval records.

## Interactive CLI

Run `sh start.sh` from this skill or `.\start.bat` on Windows. Choose L for this computer or S for a verified SSH session. Use O to select the project directory on that host. D checks inputs and tools. G previews the naming registry and collision report. Enter rows interactively or supply a project-relative CSV such as `inputs/naming.csv` with headers `project,environment,component,resource,owner`. W followed by WRITE saves new drafts under `outputs/`. T verifies the latest saved files. P shows the full workflow, including work requiring expert review or external integrations. Z opens read-only events and X returns. The CLI does not approve or publish drafts.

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
