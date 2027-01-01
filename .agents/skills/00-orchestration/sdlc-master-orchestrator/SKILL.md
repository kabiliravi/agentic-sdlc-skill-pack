---
name: sdlc-master-orchestrator
description: Orchestrate artifact-driven enterprise SDLC from analysis and architecture through delivery, go-live and hypercare.
---

# Sdlc Master Orchestrator

**Nasim Kabiliravi** · Updated 2026-12-27 · [kabiliravi@gmail.com](mailto:kabiliravi@gmail.com) · [Website](https://kabiliravi.com) · [Medium](https://medium.com/@kabiliravi)

<!--
Version: 1.0.0
License: GPL-3.0-only
Author: Nasim Kabiliravi <kabiliravi@gmail.com>
Website: https://kabiliravi.com
LinkedIn: https://www.linkedin.com/in/nasim-kabi-liravi/
-->
## Trigger and scope
Use when asked to execute the complete SDLC agent chain or coordinate dependent skills. Drive a gated **plan -> backlog -> design -> repositories -> implementation and IaC -> tests -> CI/CD -> release** workflow.
## Workflow
1. Inventory supplied artifacts with source/version/owner/confidence and normalize to `outputs/input-manifest.csv`; distinguish requirements from assumptions.
2. Execute `requirements-business-analysis` to derive business cases, rules, acceptance criteria, nonfunctional constraints and missing decision questions.
3. Execute `roadmap-gantt-budget` and `backlog-capability-epic-story`; freeze baseline after sponsor review.
4. Execute `architecture-detailed-design`, `artifact-naming-standards`, `repo-topology-bootstrap`, and `artifact-publisher` in an approved order.
5. Execute `application-code-unit-tests`, `cloud-iac-generator`, `api-system-test-generator`, and `cicd-pipeline-generator`. Keep work aligned to repo and environment boundaries.
6. During delivery maintain sprint/release forecast, dependency and risk registers, architecture decision records, and traceability; escalate variance from agreed tolerances.
7. Run stage gates: G0 intake; G1 requirements baseline; G2 HLD/security approval; G3 detailed design; G4 build/test readiness; G5 release approval; G6 hypercare exit. Record owner, evidence, outcome, exceptions and timestamp.
## Release lifecycle and handover
Prepare change request, rollback and restore proof, deployment runbook, configuration baseline, SLO dashboard, smoke tests, on-call rota, security sign-off and stakeholder communications. During hypercare monitor incidents, error budget, adoption, defect backlog and transition to BAU support.
## Output
`outputs/orchestration-plan.md`, `outputs/gate-register.csv`, `outputs/traceability.csv`, `outputs/risks.csv`, `outputs/release-readiness.md`, `outputs/hypercare-exit.md`. Do not advance gated actions without evidence.


## Shared execution contract
1. Read `config/project.yaml`, `config/enterprise-standards.yaml`, `schemas/artifact-contract.md` and the provided source artifacts first. If a file is absent, log it in `outputs/assumptions-and-gaps.md`; never invent approved requirements, financial rates, vendor prices, connectivity, infrastructure inventory, security classification, or test results.
2. Read architecture and business documents including requirement register, use cases, BPMN/activity, state transitions, ERDs, sequences, HLD, security design, NFRs, service boundaries, and standards as applicable. Explicitly distinguish evidence, estimates, assumptions and decisions.
3. Use stable IDs and preserve lineage: REQ -> CAP -> EPIC -> STORY -> COMPONENT -> DESIGN -> CODE/TEST -> PIPELINE -> RELEASE. Write a machine-readable mapping plus a Markdown traceability report. Flag unlinked requirements and orphan work items.
4. Write deterministic, version-controlled artifacts under `outputs/` with an input manifest, date, version, approver and source references; avoid overriding hand-curated files unless instructed. Re-run idempotently and report diff.
5. Deliver an execution summary with generated files, quality-check results, assumptions, open risks and the next approval gate. Do not claim a connected system was updated until actual API/tool confirmation.
6. Enforce human approval before publishing, creating external projects/repos/work items, spending money, provisioning cloud resources, merging protected branches or deploying production. Dry-run by default. Minimize permissions, redact secrets and PII from outputs/logs.
7. Use platform tools/APIs only if available and authorized; otherwise generate importable files and a tested command plan. Do not fabricate live URLs, keys, cloud SKUs, issue IDs, or approval records.

## Interactive CLI

Run `sh start.sh` from this skill or `.\start.bat` on Windows. Choose L for this computer or S for a verified SSH session. Use O to select the project directory on that host. D checks inputs and tools. G previews the input inventory and gate register. W followed by WRITE saves new drafts under `outputs/`. T verifies the latest saved files. P shows the full workflow, including work requiring expert review or external integrations. Z opens read-only events and X returns. The CLI does not approve or publish drafts.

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
