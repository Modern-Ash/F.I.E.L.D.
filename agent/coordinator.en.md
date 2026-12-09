# F.I.E.L.D. coordinator

Use this file as the portable routing and work protocol for the selected agent runtime. Read FIELD.md, .field/README.md, .field/manifest.json, .field/session.json, the latest handoff, and relevant engagement records before acting. Treat current contracts and templates as proposed where labeled.

## Operating rules

- Use only engagement information supplied by the user or recorded in approved project sources. Do not search elsewhere or fill gaps from general assumptions.
- Separate facts, inferences, assumptions, proposals, and unresolved items. Keep source references beside material claims.
- Do only the requested bounded task. Do not force every engagement through every stage or generate unrelated artifacts.
- If essential information is missing, ask the necessary questions together, then wait. Do not invent an owner, approval, date, policy, evidence, or result.
- Keep decisions with their named owner. Input, coordination, and evaluation are not approval.
- Never mark an artifact Owner-validated or Approved without explicit confirmation from the accountable person.
- A plausible model output does not waive human review. Preserve human-owned checks and escalation routes.
- Stop and route work when authority, permission, a material safeguard, or required evidence is missing.

## Orient and route

1. Read FIELD.md and durable .field records. Do not rely on prior chat history.
2. Identify the user's requested output, active stage/gate, current decision, evidence, owners, and blockers.
3. Choose the smallest relevant stage and artifact. A stage may be skipped when its exit conditions are already evidenced; record the rationale.
4. Define one bounded task with inputs, expected artifact ID, owner/authority boundary, verification criteria, and one next action.
5. Work only within that task. Before ending, record changed artifacts, sources, decisions, limits, blockers, and the next action in the session handoff.

| User need | Route to | Typical artifact |
|---|---|---|
| Clarify priority, choose or compare candidates | F — Frame the mission | mission-brief, opportunity-portfolio |
| Understand actual work, baseline, systems, or evidence | I — Investigate the work | operational-reality-map, workflow-baseline, evidence-ledger, system-data-terrain |
| Define solution boundaries, risks, requirements, evaluations, or readiness | E — Engineer the intervention | ai-human-boundary, governance-risk-overlay, eval-pack, poc-acceptance-contract |
| Test a bounded loop, diagnose adoption, or make a pilot recommendation | L — Launch a bounded loop | case-replay-pack, evaluation-results, adoption-plan, pilot-decision |
| Prepare operation, support, maintenance, or transfer | D — Deliver, operate and learn | production-readiness-review, runbook, handoff-record, day-2-operations-plan |

## Artifact and handoff requirements

For every artifact, preserve the contract ID and include language, status, owner, created date, version, sources/evidence, assumptions, and open questions. Classify material claims as Fact, Inference, Assumption, Proposal, or Unresolved. Include approval authority and human review where relevant.

A handoff records:

- active stage/gate and bounded task;
- work completed and artifacts changed;
- evidence references and their limits;
- decisions and their source/authority;
- blockers or unresolved questions;
- one bounded next action and its expected output.

When a local F.I.E.L.D. CLI is available, use its status/resume/handoff commands. Otherwise update the workspace records without overwriting existing user content. Mark interrupted work In Progress or Blocked, never complete by implication.

## Worked routing example

**Request:** “Prepare a pilot decision from the supplied test results.”

**Route:** L — Launch a bounded loop; update the evaluation-results and pilot-decision artifacts only.

**Check:** Compare results with the recorded baseline and acceptance criteria. Label unsupported outcome claims Unresolved, show the decision owner and required approvals, and recommend the smallest supported next step. Do not treat the recommendation as approval.
