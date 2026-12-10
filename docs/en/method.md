# F.I.E.L.D. method — five stages

<!-- language-link -->
[Español](../es/method.md)

F.I.E.L.D. follows a **five-stage default route**. It is modular rather than a mandatory waterfall: revisit a stage when evidence changes, or skip one only when its exit evidence exists and the rationale is recorded.

| Stage | Name | Exit gate |
|---|---|---|
| **1 of 5 · F** | Frame the mission | **G0 · Mission fit** |
| **2 of 5 · I** | Investigate the work | **G1 · Reality sufficiency** |
| **3 of 5 · E** | Engineer the intervention | **G2 · Build-ready** |
| **4 of 5 · L** | Launch a bounded loop | **G3 · Pilot decision** |
| **5 of 5 · D** | Deliver, operate and learn | **G4 · Operational acceptance** |

## Stage 1 of 5 — F · Frame the mission

Clarify the business priority, work problem, intended outcome, affected operators, decision owner, and opportunity hypothesis. Compare impact, effort, and confidence; sequence up to three opportunities as First, Next, and Later.

**Artifacts:** `mission-brief`, `stakeholder-decision-map`, `opportunity-portfolio`, `value-hypothesis`.

**G0:** a specific opportunity, accountable business owner or explicit ownership gap, bounded scope, and answerable evidence question are visible.

## Stage 2 of 5 — I · Investigate the work

Reconstruct actual work with operators: trigger, inputs, steps, handoffs, exceptions, friction, human judgment, systems, data, and baseline. Classify evidence by the strongest level it supports.

**Artifacts:** `operational-reality-map`, `workflow-baseline`, `evidence-ledger`, `system-data-terrain`.

**G1:** workflow claims have operator support; baseline and its limits are visible; material dependencies and evidence gaps are recorded.

## Stage 3 of 5 — E · Engineer the intervention

Design around the observed outcome and workflow. Define AI/human responsibilities, safeguards, permissions, requirements, architecture, representative evaluations, and readiness conditions.

**Artifacts:** `system-problem-frame`, `ai-human-boundary`, `state-action-evidence-model`, `governance-risk-overlay`, `architecture-decision-record`, `eval-pack`, `poc-acceptance-contract`.

**G2:** scope, owners, safeguards, tests, acceptance criteria, evidence needs, and open decisions are explicit. Readiness is not approval to deploy.

## Stage 4 of 5 — L · Launch a bounded loop

Build and evaluate the smallest authorized workflow. Preserve human review, record operator signals, diagnose adoption barriers, plan support, and compare results with baseline.

**Artifacts:** `minimum-viable-loop`, `case-replay-pack`, `evaluation-results`, `field-signal-log`, `adoption-plan`, `pilot-decision`.

**G3:** the workflow owner reviews evidence and recommends Revise, Pause, Stop, Continue within current authority, or requests separate approval to Expand.

## Stage 5 of 5 — D · Deliver, operate and learn

Prepare operational ownership, monitoring, incident response, rollback, support, maintenance, and transfer. Capture reusable learning within permitted reuse boundaries.

**Artifacts:** `production-readiness-review`, `day-2-operations-plan`, `runbook`, `handoff-record`, `expansion-roadmap`, `asset-distillation-log`.

**G4:** the receiving operating owner accepts responsibilities, support routes, monitoring, maintenance, and open conditions.

## Handoff rule

Every transition records its trigger, inputs and evidence limits, recipient, next action, and decision authority. Coordination is not approval; a recommendation is not authorization.

For the detailed stage-by-stage procedure, roles, and examples, see the [end-to-end operating playbook](guides/end-to-end-playbook.md). For the artifact-level input/output map, see [artifact flow](artifact-flow.md).
