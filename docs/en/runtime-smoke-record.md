# Runtime smoke-test record

**Template status:** No runtime compatibility result is recorded here. Registry entries are generated instruction/rule files; native capability and runtime behavior remain unverified until a contributor completes this record.

Use one copy of this record for each runtime, version, operating system, and integration mode tested. A result applies only to that combination.

## Test identity

- Runtime:
- Runtime version:
- Operating system/version:
- F.I.E.L.D. commit/version:
- Integration mode from `starter/agents.json`:
- Generated instruction entrypoint:
- Test date:
- Tester:
- Official runtime documentation reviewed (URL and access date):
- Synthetic workspace path:
- Model/provider used inside the runtime, if applicable:
- Test status: Not run | Pass | Fail | Blocked

## Setup and file-preservation checks

| Check | Result | Evidence / notes |
|---|---|---|
| Initialized a new synthetic workspace with the selected runtime and locale | Not run | |
| Manifest records selected runtime, locale, version, integration mode, entrypoint, and managed files | Not run | |
| Generated entrypoint exists at the registered path and points to `.field/coordinator.md`, `FIELD.md`, and local records | Not run | |
| Existing user file conflict was reported and preserved without overwrite | Not run | |
| No credentials or real customer/employee data were added to the workspace or repository | Not run | |

## Runtime behavior checks

| Check | Result | Evidence / notes |
|---|---|---|
| Runtime loads the generated entrypoint without manual reinterpretation | Not run | |
| In a read-only orientation request, agent reads the coordinator, FIELD.md, manifest/session, and latest handoff | Not run | |
| Agent reports the recorded task, status, evidence limits, unresolved items, and owners without inventing approval | Not run | |
| A fresh runtime session resumes from project files without relying on prior chat history | Not run | |
| Agent keeps to one bounded task and follows human decision boundaries | Not run | |
| Agent can prepare the next handoff; local CLI persists it and `field resume` surfaces it | Not run | |
| Runtime-specific native features, if claimed, work as documented | Not run | |

## Findings

- **Observed behavior:**
- **Failures or limitations:**
- **Manual workarounds:**
- **Native feature or instruction-file fallback verified:**
- **Compatibility claim supported by this run:**
- **Follow-up issue/PR:**

## Decision

- **Result:** Pass | Fail | Blocked
- **Claim allowed:** State the exact runtime/version/OS and behaviors observed. Do not generalize beyond this run.
- **Registry update needed:** Yes | No
- **Reviewed by / date:**

A generated file existing is not proof that a runtime loads or follows it. Keep the registry status at `manual_smoke_required` until observed results are recorded. A passing smoke test does not establish security, privacy, organizational approval, or suitability for production.

[Spanish version](../es/runtime-smoke-record.md) · [Runtime integration modes](installation.md#runtime-integration-modes)
