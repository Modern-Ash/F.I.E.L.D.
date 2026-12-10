# F.I.E.L.D. workflow — five explicit stages

<!-- language-link -->
[Español](../../es/guides/playbook-fin-a-fin.md)

**Status: Proposed operating guidance.** This is the stage-by-stage route through an F.I.E.L.D. engagement. The stage and artifact contracts remain proposed until reviewed. The stages describe the work; they do not grant access, approval, or authority.

## The five stages

Use this sequence as the default route. F.I.E.L.D. is not a mandatory waterfall: return to a stage when evidence changes, and skip a stage only when its exit evidence already exists and the reason is recorded.

| Order | Stage | Main question | Gate | Main outputs |
|---|---|---|---|---|
| **1 of 5** | **F — Frame the mission** | Which business opportunity and outcome should be pursued? | **G0 — Mission fit** | Mission, decision map, opportunity portfolio, value hypothesis |
| **2 of 5** | **I — Investigate the work** | How does the workflow actually operate, and what evidence is available? | **G1 — Reality sufficiency** | Workflow map, baseline, evidence ledger, systems/data map |
| **3 of 5** | **E — Engineer the intervention** | What should change, what may AI do, and how will it be tested safely? | **G2 — Build-ready** | Problem frame, AI/human boundary, controls, architecture, evaluation and acceptance plan |
| **4 of 5** | **L — Launch a bounded loop** | What happens in a limited test, and what does its evidence support? | **G3 — Pilot decision** | Bounded workflow, test results, operator signals, adoption plan, pilot recommendation |
| **5 of 5** | **D — Deliver, operate and learn** | Who accepts operations, supports the workflow, and maintains it? | **G4 — Operational acceptance** | Readiness review, operations plan, runbook, handoff, expansion and reusable learning |

```mermaid
flowchart LR
    F["1/5 · F — Frame"] --> G0{"G0 · Mission fit"}
    G0 --> I["2/5 · I — Investigate"]
    I --> G1{"G1 · Reality sufficiency"}
    G1 --> E["3/5 · E — Engineer"]
    E --> G2{"G2 · Build-ready"}
    G2 --> L["4/5 · L — Launch"]
    L --> G3{"G3 · Pilot decision"}
    G3 --> D["5/5 · D — Deliver"}
    D --> G4{"G4 · Operational acceptance"}
    E -. "Revise design" .-> I
    L -. "Revise and retest" .-> E
    D -. "New scope or learning" .-> F
```

A gate is a review point, not automatic approval. If its exit check is not met, record the gap and return to the stage that can resolve it. A missing owner, permission, approval, safeguard, or essential evidence blocks dependent work.

## How to work each stage

Use the same six fields every time:

1. **Purpose** — what this stage must resolve.
2. **Entry inputs** — information and decisions needed to begin.
3. **Work steps** — actions performed with users, owners, and specialists.
4. **Artifacts** — durable records produced or updated.
5. **Exit check** — evidence needed to move forward.
6. **Handoff** — trigger, recipient, inputs, next action, and decision authority.

Do not mark an artifact Owner-validated or Approved until the accountable person explicitly confirms it. For each artifact, keep its stable ID and record language, status, owner, date, version, sources, assumptions, open questions, and decision authority. Classify material claims as Fact, Inference, Assumption, Proposal, or Unresolved.

---

## Stage 1 of 5 — F: Frame the mission

**Purpose:** Select a business opportunity, define the outcome to pursue, identify the people and decisions involved, and state what evidence could change the recommendation.

### Entry inputs

- A business priority.
- Two or three work problems, delays, or repetitive tasks supplied by people close to the work, when available.
- The chosen engagement context and its data-use boundary.
- Existing approved evidence or prior decisions, if available.

Not knowing the solution is acceptable at this stage. Start with the work; do not assume AI is the answer.

### Work steps

1. State the business priority in plain language and identify the operators and people affected.
2. Describe the work problem and distinguish observed facts from explanations or hypotheses.
3. State the intended observable outcome. Name what should improve in the work and which business result it may contribute to.
4. Identify the sponsor, initiative lead, functional leader, workflow owner, users, technical and governance partners, and the decisions each role may own. Mark unknown people or authority Unresolved.
5. Compare candidate opportunities:
   - **Impact:** frequency, reach, and relationship to the stated priority.
   - **Effort:** workflow complexity, consistency, governance, system/data dependencies, responsible testing, review, and support.
   - **Confidence:** factual support and material assumptions that could change the impact or effort judgment.
6. Sequence up to three candidates as **First**, **Next**, and **Later**. Leave unavailable choices unresolved; this is an adaptable roadmap, not a delivery commitment.
7. Define the evidence question and one immediate action that could resolve it.
8. Where useful, record a leader's firsthand-use commitment: the low-risk task, the human check, and the learning to share. Capture failure constructively and route decisions requiring sponsorship.

### Artifacts created or updated

- `mission-brief` — priority, problem, outcome, scope, affected people, accountable owner, decision, and evidence question.
- `stakeholder-decision-map` — roles, decision boundaries, required input/approval, and escalation gaps.
- `opportunity-portfolio` — candidates, impact/effort/confidence, evidence, assumptions, and First/Next/Later.
- `value-hypothesis` — intended work change, business contribution, baseline question, and early success/failure signals.

### Exit check: G0 — Mission fit

Move to Stage 2 when one opportunity is specific enough to investigate, the outcome and scope are understandable, an accountable business owner is named or the gap is explicit, and there is an answerable evidence question. G0 does not authorize an experiment.

### Handoff: F → I

- **Trigger:** The selected opportunity is clear enough to examine in the real workflow.
- **Sender:** Initiative lead, with the business/workflow owner.
- **Recipient:** Workflow owner and intended users who can describe the actual work.
- **Inputs:** Mission brief, selected opportunity, intended outcome, known roles, assumptions, and open questions.
- **Next action:** Walk through the current workflow and establish what evidence is available.
- **Authority:** The business owner confirms priority; the workflow owner validates process facts. Unknown decision authority stays Unresolved.

---

## Stage 2 of 5 — I: Investigate the work

**Purpose:** Establish a grounded view of current work, its friction and judgment points, baseline performance, evidence strength, and system/data constraints.

### Entry inputs

- Stage 1 artifacts and the selected opportunity.
- Workflow walkthroughs or examples from intended users and the workflow owner.
- Approved process records and system/data information.
- A baseline measure, or a clearly labeled gap in the baseline.

### Work steps

1. Bound the workflow: included work, affected people, intended outcome, trigger/start, endpoint, and out-of-scope work.
2. Trace a representative case from trigger to completion. Record inputs, source systems, steps, owners, handoffs, delays, repetition, rework, exceptions, and judgment.
3. Check whether the process differs by team, region, or case type. Separate observed behavior from explanations about causes.
4. Establish the baseline relevant to the outcome. Record its definition, population, sampling method, time window, source, collection owner, and limitations. Label estimates as estimates.
5. Build an evidence ledger. Use the strongest level currently supported:
   - **First Use:** people tried the technology.
   - **Repeat Use:** people returned to it for recurring work.
   - **Work Change:** the workflow or its results changed.
   - **Business Impact:** the change is connected to the intended organizational outcome.
6. Map systems and data: source/destination, required information, data ownership, permissions to confirm, dependencies, constraints, and unknowns. Do not infer policies or access rights.
7. Validate important claims with people closest to the work. Record conflicting descriptions until the owner resolves them.

### Artifacts created or updated

- `operational-reality-map` — scope, trigger, inputs, actual steps, handoffs, friction, exceptions, judgment, owners, and sources.
- `workflow-baseline` — measure, definition, population, method, time window, source, comparison point, and limitations.
- `evidence-ledger` — claim, source, evidence level, confidence, limitation, contradiction, and next evidence.
- `system-data-terrain` — systems, data, access/ownership questions, dependencies, constraints, and specialist input needed.

### Exit check: G1 — Reality sufficiency

Move to Stage 3 when the workflow boundary and important steps have operator support; the baseline is usable or its gaps are explicit; and material exceptions, data/system dependencies, and ownership questions are visible. A missing baseline may remain a condition, but must not be silently assumed.

### Handoff: I → E

- **Trigger:** The current workflow and the material evidence gaps are sufficiently clear to design a bounded change.
- **Sender:** Workflow owner, supported by initiative lead.
- **Recipient:** Workflow owner, technical partner, and relevant governance specialists.
- **Inputs:** Current-state map, baseline, evidence ledger, systems/data map, user examples, and unresolved constraints.
- **Next action:** Define the better outcome, step-level AI/human responsibilities, safeguards, and evaluation requirements.
- **Authority:** Workflow owner confirms process standards; data, security, privacy, and technical owners decide within their areas.

---

## Stage 3 of 5 — E: Engineer the intervention

**Purpose:** Design the smallest bounded intervention that addresses observed friction, preserves human accountability, and can be evaluated against observable requirements.

### Entry inputs

- Stage 1 mission and value records.
- Stage 2 workflow, baseline, evidence, and system/data records.
- Confirmed process standards and specialist input.
- Explicit unresolved permissions, approval boundaries, and exclusions.

### Work steps

1. Restate the problem in workflow terms and set scope, trigger, start/end, affected people, and exclusions.
2. Define observable success signals, failure signals, and safeguards. For each, specify source, collection method, reviewer, and response.
3. Assign a responsibility at every step:
   - **AI completes:** bounded, repeatable work with clear inputs/outputs and observable, recoverable errors.
   - **AI supports with human review or approval:** AI prepares or flags work; a person verifies and decides whether it proceeds.
   - **Person completes:** judgment, accountability, consequential decisions, or work that is not authorized for automation.
4. Specify required human checks, approver, referral triggers, correction path, and fallback when AI is unavailable or wrong.
5. Define states, actions, permissions, and evidence: preconditions, allowed actors, outputs to record, failure states, recovery, and audit evidence.
6. Record material risks and controls: affected people, prevention/detection, accountable owner, specialist input, required approval, escalation, residual uncertainty, and pause/stop condition. Do not invent policy or risk likelihood.
7. Record architecture options, constraints, trade-offs, decision owner, approval status, and revisit triggers.
8. Prepare representative evaluation cases: routine, unusual, missing/inconsistent input, and failure/exception cases where relevant. Define expected result, reviewer, criteria, severity, and failure conditions before running them.
9. Consolidate confirmed items, assumptions, unresolved decisions, required approvals, and readiness recommendation.

### Artifacts created or updated

- `system-problem-frame` — bounded problem based on observed work.
- `ai-human-boundary` — step-level AI and human responsibilities and checks.
- `state-action-evidence-model` — states, actions, permissions, evidence, and recovery.
- `governance-risk-overlay` — owners, safeguards, risks, approvals, and escalation.
- `architecture-decision-record` — options, constraints, trade-offs, and proposed/accepted decision.
- `eval-pack` — representative cases and observable criteria.
- `poc-acceptance-contract` — bounded scope, reviewers, acceptance, stop conditions, and required approvals.

### Exit check: G2 — Build-ready

Proceed to Stage 4 only when scope, owners, AI/human boundary, safeguards, requirements, test cases, acceptance criteria, evidence plan, and unresolved decisions are explicit enough for the next authorized work. “Build-ready” is not permission to use data, deploy, or expand.

### Handoff: E → L

- **Trigger:** The design can be tested within a defined scope and the required approvals for that test are confirmed.
- **Sender:** Workflow owner and technical partner.
- **Recipient:** Pilot/test owner, intended users, and evaluators.
- **Inputs:** Acceptance contract, test pack, human checks, approved data/scope, baseline, support route, stop conditions.
- **Next action:** Configure or build the minimum viable loop and execute the agreed cases.
- **Authority:** The named owner authorizes the test. If authority or data permission is unresolved, do not begin the dependent test.

---

## Stage 4 of 5 — L: Launch a bounded loop

**Purpose:** Test the smallest useful end-to-end workflow, support intended users, collect evidence, and recommend the smallest defensible next decision.

### Entry inputs

- Approved test scope and authority.
- Stage 3 acceptance contract, evaluation pack, AI/human boundary, and safeguards.
- Baseline, authorized or synthetic data, named reviewers, and an exception/support route.

### Work steps

1. Configure the minimum viable loop: trigger, inputs, AI step, human review, output, exception route, logging, and recovery/rollback.
2. Run representative cases and compare outputs against criteria defined in Stage 3. Record failures, revisions, sample, method, and coverage limits.
3. Preserve every required human check. Record whether it happened; a good-looking output is not evidence that review occurred.
4. Log operator signals: steps, elapsed time, revisions, abandonment, exceptions, quality, incidents, workarounds, and support demand.
5. Diagnose the primary adoption barrier from evidence. Check awareness and access; then consider confidence, relevance, workflow fit, support, trust, and safeguards. Match support to the actual barrier.
6. Use 30/60/90-day planning windows:
   - **First 30 days — Establish:** suitable cases, review ownership, exception route, routine/unusual practice; observe steps, time, revisions, and abandonment. Decide whether the process is workable enough to continue within the bounded pilot.
   - **By 60 days — Reinforce:** resolve friction, update guidance, support repeat use inside the existing scope; review repeat use, task time, revisions, quality, exceptions, and support demand. Decide Continue, Revise, or Pause; do not expand on this checkpoint alone.
   - **By 90 days — Review and decide:** compare pilot evidence with baseline; review adoption, workflow performance, quality, risk, and contribution to intended outcomes. Recommend Continue, Change/Revise, Pause, Stop, or Expand, subject to required approvals.
7. Tailor the value story without changing the facts: sponsor gets decision/uncertainty/approval ask; manager gets behaviors and monitoring; team gets usage steps, human checks, and feedback route.
8. Record the recommendation, conditions, decision authority, evidence still needed, and one next action.

### Artifacts created or updated

- `minimum-viable-loop` — end-to-end test workflow and recovery path.
- `case-replay-pack` — versioned routine, edge, and exception cases.
- `evaluation-results` — results, failures, method, evidence strength, and limitations.
- `field-signal-log` — operator observations, exceptions, friction, and follow-up.
- `adoption-plan` — audience, stage, barrier, matched support, 30/60/90 plan, and rhythm.
- `pilot-decision` — Revise, Pause, Stop, Continue, or Expand recommendation and conditions.

### Exit check: G3 — Pilot decision

Review evidence, baseline, safeguards, ownership, capacity, and authority together. The outcome may be Revise, Pause, Stop, Continue within the authorized scope, or a request for separate expansion approval. Pilot results alone never authorize expansion.

### Handoff: L → D

- **Trigger:** Evidence and the decision owner support transition planning; required approval to proceed is explicit.
- **Sender:** Workflow owner and initiative lead.
- **Recipient:** Named operational owner, technical/support owners, and required approvers.
- **Inputs:** Pilot decision, test/evaluation results, adoption signals, unresolved risks, operating requirements, and approval record.
- **Next action:** Complete operational readiness and accept support/maintenance responsibilities.
- **Authority:** The receiving owner must accept operations; production or expansion approval belongs to the authorized organization decision-maker.

---

## Stage 5 of 5 — D: Deliver, operate and learn

**Purpose:** Transfer a separately authorized workflow into accountable operations, maintain it, and capture reusable learning without broadening the approved scope.

### Entry inputs

- Stage 4 decision supporting transition.
- Required approvals for operational use, data, access, and scope.
- A receiving owner and confirmed technical, support, monitoring, and escalation contacts.
- Known limits, test coverage, safeguards, and recovery needs.

### Work steps

1. Review readiness: accountable workflow owner, supported users, human checks, data/access approvals, technical reliability, support coverage, monitoring, incident response, rollback, and open risks.
2. Define day-2 operations: what to monitor, who reviews it, how changes are controlled, how access is reviewed, how guidance is maintained, and when to pause or retire use. Agree cadence and thresholds; do not invent them.
3. Write the runbook for normal operation, exceptions, correction, escalation, outage, evidence capture, recovery, and rollback. Link to authoritative organizational procedures.
4. Record the operational handoff: trigger, recipient, transferred artifacts, next action, owner acceptance, decision authority, limitations, support route, and unresolved items.
5. Plan expansion as a new bounded decision with its own evidence gate, affected people/work, dependencies, safeguards, approvals, stop conditions, and baseline.
6. Distill reusable patterns only when permitted. Record provenance, version, reuse limits, and maintenance owner; exclude unapproved or engagement-specific data.
7. Route new incidents, evidence, and material changes back to the stage that owns the decision. Changes in workflow, data, model, or user group may require returning to I, E, or L.

### Artifacts created or updated

- `production-readiness-review` — evidence, controls, approvals, and readiness gaps.
- `day-2-operations-plan` — owner, monitoring, support, change, maintenance, and retirement.
- `runbook` — normal operation, exception, incident, escalation, and recovery procedures.
- `handoff-record` — transfer, acceptance, scope, authority, and outstanding conditions.
- `expansion-roadmap` — proposed next scopes and their evidence/approval gates.
- `asset-distillation-log` — permitted reusable patterns and provenance.

### Exit check: G4 — Operational acceptance

The receiving owner explicitly accepts responsibility, support and escalation routes, monitoring, human checks, maintenance, and remaining conditions. If ownership or required approval is absent, do not transition.

### Handoff: D → operations / F

- **Trigger:** G4 is accepted, or new scope/evidence changes the mission.
- **Sender:** Outgoing initiative/workflow team.
- **Recipient:** Accepted operating owner; for new opportunity, the Stage 1 business/workflow owners.
- **Inputs:** Accepted runbook, operations plan, handoff record, evidence limits, and expansion conditions.
- **Next action:** Operate within approved scope, or open a new Stage 1 framing decision.
- **Authority:** Operational acceptance and any expansion decision remain with named human owners.

---

## Roles: inputs, outputs, and decision boundaries

Roles are functions, not job titles. One person may fill several roles; every decision still needs one accountable owner. Confirm actual authority with the organization.

| Role | Inputs received | Outputs/contribution | Typical stage involvement |
|---|---|---|---|
| Executive sponsor | Priority, evidence-based value story, blockers, resource/approval request | Direction, sponsorship, resources/barrier decisions, approvals in their remit | F, L, D |
| AI initiative lead | Strategy context, owners, evidence, decisions, blockers | Coordinates stages, tracks evidence, prepares handoffs and sponsor brief; does not approve for others | All |
| Functional/department leader | Workflow impact, capacity, quality/risk evidence, scope proposal | Functional outcome/capacity decisions; approval for introduction or expansion when authority is confirmed | F, L, D |
| Workflow owner | Operator walkthrough, baseline, exceptions, design and test results | Process standards, workflow acceptance/revision, operational monitoring and ownership | All |
| Technical administrator | Approved access/configuration request, system/data boundary | Access/configuration within delegated authority and change record | I, E, L, D |
| Enablement partner | Audience/adoption stage, target behavior, evidenced barrier, safeguards | Practice, guidance, coaching, feedback and adoption support | F, L, D |
| Technical partner | Workflow/data map, requirements, constraints, evaluation/incident evidence | Technical design/reliability input, implementation and support plan | I, E, L, D |
| Governance partner | Use case, data, risks/controls, workflow and evidence | Specialist interpretation, required review/approval in remit, escalation advice | F, I, E, L, D |
| Intended users | Work scope, instructions, examples, expected human checks, support route | Workflow evidence, review of own work when assigned, exceptions and usability signals | I, E, L, D |

### Handoff fields

Every handoff records: **trigger**, **inputs and evidence limits**, **sender**, **recipient**, **next action**, **decision authority/approval**, **timing if agreed**, and **closure evidence**. If an owner or authority is not known, mark it Unresolved rather than infer it.

For escalation, start with authoritative organization guidance, then route security, privacy, access, policy, data ownership, technical reliability, workflow scaling, or sponsorship issues to the actual accountable specialist. See the [governance guide](governance.md).

## Ceremonies stay separate from stage definitions

A ceremony is a decision/learning checkpoint, not a fixed-calendar meeting. Use the [ceremonies guide](../ceremonies.md) for agendas and records. The usual checkpoints are:

1. Mission framing (Stage 1).
2. Reality capture and evidence review (Stage 2).
3. Intervention design and readiness review (Stage 3).
4. Build/evaluation review and adoption check-in (Stage 4).
5. Pilot readout and transition decision (Stages 4–5).
6. Production readiness, operational handoff, and learning debrief (Stage 5).

## Worked case: routine policyholder correspondence

The following is an illustrative fictional case. Its measurements are example-specific and must not be generalized.

| Stage | What the work records |
|---|---|
| **1 — F** | Prioritize routine correspondence after an approved claim decision. Intended outcome: send updates sooner while handlers verify each detail and approve every letter. |
| **2 — I** | Map gather information → draft → review → approve/refer → send. Record the stated 2.4-business-day median baseline and the friction of switching/copying between systems. |
| **3 — E** | AI may prepare a draft from approved sources and flag gaps; handler verifies details, checks wording/tone, and decides to approve or refer. |
| **4 — L** | Evidence: 26/40 handlers used the workflow more than once; reviewed drafts needed fewer wording revisions. The 18-to-11-minute statistic is described inconsistently across supplied materials (sampled median drafting time versus mean/selection time), so reconcile its definition and method. Current evidence supports Work Change, not proven business impact on sending time. Continue is the selected next step only within the bounded pilot; authority and exact scope remain unresolved. |
| **5 — D** | No formal production/expansion approval, dates, named owners, or routine-use authority are recorded. Transition remains blocked until those decisions and operational ownership are confirmed. |

The most useful next evidence is whether correspondence is sent sooner than the 2.4-business-day baseline, while preserving handler verification and approval.

## Related guides

- [Stage and artifact contracts](../../../contracts/stages.json)
- [Artifact template catalog](../../../templates/en/index.md)
- [Artifact flow: inputs and outputs](../artifact-flow.md)
- [Ownership, governance, and handoffs](governance.md)
- [Adoption and operating rhythm](adoption.md)
- [Workflow design, testing, and delivery](workflow-delivery.md)
- [Ceremonies](../ceremonies.md)
- [F.I.E.L.D. method overview](../method.md)

[Spanish version](../../es/guides/playbook-fin-a-fin.md)
