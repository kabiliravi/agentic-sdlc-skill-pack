# Define acceptance once and verify it from requirements through release

## Problem statement

The requirements, backlog, implementation and QA skills can interpret the same feature differently. A test written from the implementation can pass while the user cannot complete the task. A release reviewer needs evidence of which approved behavior was tested, against which version and build.

## Original LinkedIn feedback

Source: **Building the Agentic SDLC Skill Pack** LinkedIn discussion. [Related article](https://medium.com/@kabiliravi/building-the-agentic-sdlc-skill-pack-74de93f9ae3d). The supplied excerpt did not identify the first reviewer by name.

> AI-First Software Architect · Built 5 multi-tenant SaaS products across healthcare, HR, education, fitness & inventory · .NET | Node.js | React | PostgreSQL
>
> 2h
>
> The handoff I'd watch is between your requirements skill and your testing skill. In the Claude Code plugin we ship features through, a product-owner agent writes acceptance criteria before any code, and the QA agent tests against that exact text, so "done" gets defined once instead of reinterpreted at every stage. Agents write code fast, and the slow part is writing that down first. Do your 16 skills share one artifact for "done", or does each stage carry its own?

## Understanding the problem

This concern is valid. A requirement to export a website as a ZIP can become a download button for the analyst, an archive service for the architect and an HTTP 200 assertion for QA. The archive might contain no local images. Everyone could report success. Agents can amplify this drift by inferring expectations from one another’s output.

The existing SKILL.md instructions already request stable IDs, traceability, Gherkin scenarios and positive, negative and boundary tests. The executable handoff is incomplete.

| Component | Current evidence | Missing guarantee |
|---|---|---|
| requirements-business-analysis | requirements-register.csv stores acceptance_method | Which exact behavior was approved? |
| backlog-capability-epic-story | stories.csv has a separate acceptance field | Does it refer to the approved revision? |
| application-code-unit-tests | Decision-table tests | Does every applicable rule reference a criterion? |
| api-system-test-generator | inputs/api-tests.csv has test_id, path, expected_status | Does the test verify the outcome beyond HTTP status? |
| Product builder and orchestrator | Brief, readiness checklist and lineage instructions | Can release automation reject stale or missing evidence? |

## Proposed solution

Start with the existing requirements and orchestration skills. Give the product owner responsibility for approving meaning and QA responsibility for independent examples and coverage. An AI agent may propose a clarification. Only an authorized reviewer may approve a changed baseline.

```mermaid
flowchart TD
  R[Requirement and source] --> P[Product owner drafts criteria]
  P --> A{Human approval}
  A -->|Revise| P
  A -->|Approve| V[(Versioned acceptance registry)]
  V --> D[Design and implementation]
  V --> Q[Independent QA scenarios]
  D --> B[Build under test]
  B --> T[Execute mapped tests]
  Q --> T
  T --> G{All required evidence current and passing?}
  G -->|No| F[Report missing, failed or stale criterion IDs]
  F --> D
  G -->|Yes| L[Check team DoD and release controls]
```

### Separate the four decisions

| Decision | Owner | Evidence |
|---|---|---|
| Definition of Ready | Product owner and team | Scope understood, dependencies and ambiguities resolved |
| Feature acceptance | Product owner and QA | Specific observable behavior and approved examples |
| Definition of Done | Engineering team | Review, security, accessibility, tests and documentation |
| Release authorization | Release owner | Deployment readiness, risk decisions, rollback and approvals |

### Canonical artifact and lifecycle

1. Keep source requirements under requirements/ and a canonical acceptance-criteria.yaml beside them. Define a versioned schema. Allocate immutable IDs independent of row order. Reject duplicate or dangling IDs. Preserve retired IDs.
2. Store readiness, done and release rules in governance/. Use a protected Git review to record approver and approved commit. A model-supplied approved flag alone cannot authorize delivery.
3. Reference IDs from stories, architecture decisions, code reviews, tests and GitHub Issues. Render exact criterion wording into specifications/features/*.feature and reports from the pinned baseline. Reject divergent copies. Keep QA free to add adversarial cases without silently changing the agreed behavior.
4. Produce traceability/requirements-mapping.json and a readable report. Record requirement, capability, epic, story, criterion revision, component, test ID, build SHA, environment, result and evidence URL. Support many tests per criterion and multiple criteria per test.
5. On edits create a new revision. Show the wording diff, invalidate affected evidence, request review and rerun impacted checks. Retain prior baselines for released versions. Resolve conflicts through the product owner.

Illustrative proposed record for agentic-website-builder, pending product review.

```yaml
feature: FEATURE-003
requirement: REQ-012
story: STORY-008
revision: 1
status: proposed
owner: product-owner
criteria:
  - id: AC-001
    text: The ZIP contains index.html at its root.
    mandatory: true
    verification: automated
  - id: AC-004
    text: The exported page renders with required assets when offline.
    mandatory: true
    verification: browser
```

### Pilot scenario and test design

| ID | Proposed expectation | Independent check |
|---|---|---|
| AC-001 | Root index.html exists | Inspect the ZIP contents |
| AC-002 | Local CSS and JavaScript included | Resolve relative references |
| AC-003 | Required images included | Check every local image path |
| AC-004 | Page renders offline | Browser test with network disabled |
| AC-005 | Private exports restricted to owner | Request with a second test account and verify no archive |
| AC-006 | Failures explain recovery | Simulate an export failure and inspect the message |
| AC-007 | Repeated requests preserve archive integrity | Exercise concurrent exports and open both archives |

Clarify size limits, overwrites and duplicate request semantics before approval. Use a browser suite for UI assertions. Keep HTTP status tests for transport behavior.

```gherkin
@AC-004
Scenario: Open an exported website offline
  Given I have exported a website with local images and styles
  And my browser has no network access and an empty cache
  When I open the extracted index.html
  Then the page renders with the required local assets
```

### CI and release gate

```mermaid
flowchart LR
  A[Approved IDs and revisions] --> J[Join by criterion and build]
  B[JUnit and manual evidence] --> J
  J --> C{Missing, failed, stale or unapproved?}
  C -->|Yes| D[Block and explain]
  C -->|No| E[Eligible for separate release review]
```

Report coverage and pass rate independently. For five mandatory criteria, four mapped and three passing, coverage is 80% and verified success is 60% of all mandatory criteria. Block the release. Treat skipped checks and absent results as unresolved. Require attributable manual evidence when automation is unsuitable. Report an empty baseline as incomplete.

## Implementation and acceptance checklist

- [ ] Agree on schema, ID policy, approval authority, change history and migration of existing free text as proposed criteria.
- [ ] Requirements and backlog reference the same revision. Reordering stories preserves IDs.
- [ ] Development and QA independently read the approved text. A mismatch or missing reference fails validation.
- [ ] Demonstrate a green HTTP 200 test and a failed offline export test blocking release.
- [ ] Prove that changing a criterion invalidates old evidence and that a previous release report remains reproducible.
- [ ] Publish a readable gap report and machine-readable mapping without credentials or private test data.
- [ ] Pilot in reporting mode, then enable mandatory gates for the pilot. Roll back the gate configuration without discarding baseline history.

Related work: local proposal 0000000002 uses this export scenario to measure incremental adoption. This issue proposes implementation, not a claim that these checks already exist.
