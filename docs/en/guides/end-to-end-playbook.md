# F.I.E.L.D. end-to-end operating playbook

<!-- language-link -->
[Español](../../es/guides/playbook-fin-a-fin.md)

**Status: Proposed operating guidance.** This playbook explains how to use F.I.E.L.D. to move from a business priority to an evidence-backed recommendation and, where separately authorized, an operating workflow. Stage and artifact contracts remain proposed until reviewed. This is a practical guide, not an approval, policy, or substitute for local governance.

F.I.E.L.D. is modular. Start at the smallest stage that can resolve the user's current question. Keep the full lifecycle visible, but do not force an engagement to complete every stage. A stage can be skipped only when its exit evidence already exists and the reason is recorded.

## What the method is intended to produce

At the end of a useful engagement, a sponsor and cross-functional partners should be able to see:

- what work and business outcome are in scope;
- why this opportunity is worth attention and what evidence supports that view;
- who owns outcomes, decisions, review, support, and escalation;
- which steps AI may perform, where it only assists, and what remains human-owned;
- what was tested, what changed, what remains uncertain, and what decision the evidence supports;
- what must happen next, by whom, and under what authority.

A strategy brief or artifact set is decision support. It does not itself grant permission to test, use data, deploy, or expand.

## Lifecycle at a glance

```mermaid
flowchart TD
    START["Request, priority, and approved context"] --> F["F · Frame the mission"]
    F --> G0{"G0 · Mission fit"}
    G0 -->|Enough evidence to investigate| I["I · Investigate the work"]
    G0 -->|Clarify priority, owner, or outcome| F
    I --> G1{"G1 · Reality sufficiency"}
    G1 -->|Workflow and gaps visible| E["E · Engineer the intervention"]
    G1 -->|Need operator evidence or baseline| I
    E --> G2{"G2 · Build-ready"}
    G2 -->|Design and test conditions explicit| L["L · Launch a bounded loop"]
    G2 -->|Change scope, safeguards, or requirements| E
    L --> G3{"G3 · Pilot decision"}
    G3 -->|Continue within authority| L
    G3 -->|Operational acceptance separately approved| D["D · Deliver, operate, and learn"]
    L -. "Revise and retest" .-> E
    D -. "New scope or reusable learning" .-> F
```

The gates are evidence reviews, not automatic approvals. A failed gate returns work to the smallest stage that can resolve the gap. An unresolved approval, permission, safeguard, or accountable owner is a stop condition for dependent work.

## Operating rules that apply in every stage

1. **Start with work and outcomes.** Do not choose a tool before understanding the workflow and the people doing it.
2. **Use authorized context only.** Keep sensitive or identifying information out of examples unless the workspace and data use are approved. Use fictional or generalized examples where needed.
3. **Trace claims.** Mark material statements as Fact, Inference, Assumption, Proposal, or Unresolved. Keep the source beside the claim.
4. **Keep evidence limits visible.** State population, sample, method, time window, and what the result does not establish.
5. **Separate input, recommendation, and approval.** Coordination or expertise does not transfer decision authority.
6. **Preserve human accountability.** A fluent or plausible output does not waive a required check, human judgment, or approval.
7. **Ask and wait when a gap blocks the work.** Do not fill missing owners, dates, evidence, policies, permissions, or approvals with guesses.
8. **Close each work session with a handoff.** Record the trigger, inputs, recipient, next action, authority, artifacts changed, and unresolved items.

For every artifact, retain the stable contract ID and the shared metadata: language, status, owner, date, version, sources, assumptions, open questions, and relevant decision authority. A proposed artifact is not Owner-validated or Approved until the accountable person explicitly confirms it.

## F — Frame the mission

**Purpose:** Choose a bounded business opportunity, identify who is affected, state the intended outcome, and clarify the decision the work should inform.

**Typical inputs**

- A stated organizational priority and two or three problems, delays, or repetitive tasks from the people doing the work.
- Any existing strategy, evidence, or prior engagement assets that are approved for this use.
- The user's chosen working context and information-use boundary.
- Initial roles, sponsorship needs, and known decision constraints.

**Work to perform**

1. Write the business priority in plain language. Name the operators and customers or other people affected.
2. Describe the work problem before naming an AI solution. Separate observations from interpretation.
3. State an observable outcome hypothesis. Describe what should be different in the work and which business result it may contribute to.
4. Identify the decision owner, workflow owner, sponsor, people who must contribute, and authority that remains unresolved.
5. Compare candidate opportunities using impact, effort, and confidence. Impact considers frequency, reach, and alignment to a stated priority. Effort includes workflow complexity, consistency, governance, dependencies, testing, review, and support. Treat the placement as a hypothesis; record evidence and assumptions.
6. Sequence up to three candidates as **First**, **Next**, and **Later**. Leave unavailable positions unresolved. The order is adaptable, not a promise to deliver all three.
7. Identify the evidence question that could change the decision. Record the next action needed to answer it.
8. If useful, define a credible firsthand-use commitment: a low-risk task, the human check, and the learning to share. Record failure or limitation constructively and route decisions that need sponsorship.

**Artifacts produced**

- `mission-brief`: priority, problem, outcome, scope, affected people, owner, decision to inform, and evidence question.
- `stakeholder-decision-map`: roles, contributions, decision rights, approvals, and escalation gaps.
- `opportunity-portfolio`: candidates, impact/effort/confidence rationale, evidence, assumptions, and First/Next/Later sequence.
- `value-hypothesis`: observable work change, intended business contribution, baseline question, and failure/safeguard signals.

**Gate G0 — Mission fit**

Proceed when a specific opportunity, an accountable business owner or explicitly unresolved ownership gap, a bounded scope, and an answerable evidence question are visible. Do not interpret this gate as authority to run an experiment.

**Ceremony — Mission framing**

Bring the initiative lead, business/workflow owner, affected users, and sponsor or decision owner as needed. Review the priority, work problem, candidate comparison, outcome hypothesis, decision rights, open questions, and next evidence action. Record decisions and who has authority to make them.

## I — Investigate the work

**Purpose:** Replace assumptions about the workflow with an evidence-backed view of how work actually happens.

**Typical inputs**

- `mission-brief`, selected opportunity, `value-hypothesis`, and `stakeholder-decision-map`.
- Walkthroughs and examples from the workflow owner and intended users.
- Authorized process records, system information, and baseline measures.

**Work to perform**

1. Bound the workflow: included work, affected people, intended outcome, trigger/start, end point, and out-of-scope work.
2. Walk through a representative case from its starting event to its completion. Capture inputs, source systems, steps, handoffs, delays, rework, exceptions, judgment points, and current owners.
3. Distinguish observed behavior from a person's explanation of why it happens. Note where evidence is missing or varies by team, region, or case type.
4. Establish the baseline measure that matches the outcome. Record definition, population, sampling approach, time window, source, owner, and known limitations. If the value is estimated, label it as such.
5. Build an evidence ledger. Classify what is demonstrated: First Use, Repeat Use, Work Change, or Business Impact. Use the strongest level available and do not claim a stronger result than it supports.
6. Map systems and data boundaries: source and destination systems, information required, access and ownership questions, dependencies, constraints, and unknowns. Do not infer policy or permissions.
7. Validate important claims with people closest to the work. Revise the map when their evidence differs; keep conflicts visible until resolved.

**Artifacts produced**

- `operational-reality-map`: scope, trigger, inputs, steps, handoffs, friction, exceptions, judgment, owners, evidence.
- `workflow-baseline`: measure, definition, population, method, time window, source, comparison point, limits.
- `evidence-ledger`: source-linked claims, evidence level, confidence, limitations, contradiction, and next evidence.
- `system-data-terrain`: systems, data needed, boundaries, dependencies, owners to confirm, and constraints.

**Gate G1 — Reality sufficiency**

Proceed when the workflow boundary and important steps are supported by operator evidence; the baseline is usable or its limitations are explicit; and material system, data, ownership, and exception gaps are visible. A weak baseline may allow design work to continue only if the missing measurement is explicitly treated as a condition, not silently assumed.

**Ceremony — Reality capture and evidence review**

Walk the workflow with users and the owner. Check a routine case and, where available, an unusual or exception case. Confirm that the map distinguishes fact from interpretation and that baseline collection is feasible. Record unresolved disagreements and who can resolve them.

## E — Engineer the intervention

**Purpose:** Design a bounded intervention around the observed work, define responsibilities and safeguards, and decide whether it is ready to enter development or testing.

**Typical inputs**

- All relevant F and I artifacts, especially the operational map, baseline, evidence ledger, and system/data terrain.
- Confirmed workflow standards, available specialist input, and known constraints.
- An explicit statement of what is not authorized or remains undecided.

**Work to perform**

1. Restate the problem in workflow terms. Define included cases, people affected, trigger, start/end, exclusions, and intended outcome.
2. Define observable success, failure, and safeguard signals. Connect each signal to a source, collection method, reviewer, and response.
3. For every workflow step, assign one boundary:
   - **AI completes:** bounded, repeatable work with clear inputs/outputs and observable, recoverable errors.
   - **AI supports with human review or approval:** AI prepares, summarizes, or flags; a named person verifies and decides whether work proceeds.
   - **Person completes:** judgment, accountability, consequential decisions, or work that is not authorized for automation.
4. Make the decision boundary operational. Specify required checks, who approves, what triggers referral, how corrections are returned, and what to do when the tool is unavailable or wrong.
5. Model states, actions, permissions, and evidence. Identify preconditions, allowed actors, recorded outputs, error states, recovery, and audit evidence. Keep access and permission questions with their actual owners.
6. Create the governance and risk overlay. For each material risk, record affected people, preventive/detective controls, owner, specialist input, approval required, escalation, residual uncertainty, and pause/stop condition. Do not invent probability or policy.
7. Record architecture choices, constraints, alternatives, trade-offs, and revisit triggers. A proposal is not an accepted decision until the decision owner confirms it.
8. Create an evaluation pack and representative test cases. Include routine, unusual, missing/inconsistent-input, and failure cases where relevant. Define expected behavior, reviewer, criteria, severity, and what constitutes a failed safeguard before running tests.
9. Bring the design together in the acceptance contract. Identify confirmed items, assumptions, unresolved decisions, required approvals, evidence needed, and recommendation: ready to define/build, revise first, or not ready.

**Artifacts produced**

- `system-problem-frame`
- `ai-human-boundary`
- `state-action-evidence-model`
- `governance-risk-overlay`
- `architecture-decision-record`
- `eval-pack`
- `poc-acceptance-contract`

**Gate G2 — Build-ready**

“Ready” means the scope, owners, boundaries, safeguards, observable requirements, representative tests, acceptance criteria, evidence plan, and open decisions are explicit enough for the next authorized work. It does not approve access to data, production release, or wider use.

**Ceremony — Intervention design review**

Review the end-to-end process, not only the model output. Include workflow users and owner, technical partner, administrator, and governance specialists when their decisions are implicated. Rehearse a normal case and a failure/exception path. Record input versus approval, change requests, remaining risks, and the named decision owner.

## L — Launch a bounded loop

**Purpose:** Test the smallest safe end-to-end workflow, support intended users, gather evidence, and make a bounded recommendation.

**Typical inputs**

- Approved scope and conditions, `poc-acceptance-contract`, `eval-pack`, baseline, and `ai-human-boundary`.
- A bounded test environment and only authorized or synthetic data.
- Named reviewers and a support/escalation route, or explicit unresolved blockers.

**Work to perform**

1. Build or configure the minimum viable loop: trigger, inputs, AI step, human review, output, exception path, logging, and recovery/rollback.
2. Replay representative cases and record results against pre-agreed criteria. Include failures and revisions, not only successful examples.
3. Keep human review in place as designed. Record whether each required check occurred; do not infer compliance from a good output.
4. Keep an operator signal log for friction, revisions, abandonment, exceptions, support demand, quality concerns, and workarounds. Separate observation from interpretation.
5. Diagnose adoption before choosing support. Check awareness and access, then assess confidence, relevance, workflow fit, support, trust, and safeguards. Match response to the evidenced primary barrier.
6. Build a 30/60/90 plan as planning windows, not invented calendar dates:
   - **First 30 days — Establish:** suitable cases, review ownership, exception route; practice routine and unusual cases; observe steps, elapsed time, revisions, and abandonment. Ask whether the revised process is workable enough to continue in the bounded pilot.
   - **By 60 days — Reinforce:** respond to friction, update guidance, support repeat use within the existing pilot; review repeat use, task time, revisions, quality, exceptions, and support demand. Decide Continue, Revise, or Pause. This checkpoint alone does not authorize expansion.
   - **By 90 days — Review and decide:** compare pilot evidence with baseline; review adoption, workflow performance, quality, risk, and contribution to the intended outcome. Recommend Continue, Change/Revise, Pause, Stop, or Expand, subject to required approvals and human review.
7. Classify evidence levels accurately:
   - **First Use:** people tried it.
   - **Repeat Use:** people returned for recurring work.
   - **Work Change:** the workflow or its results changed.
   - **Business Impact:** the change is connected to the intended organizational outcome.
8. Tailor the value story while keeping facts and limits identical. Sponsor: decision, strongest supported claim, uncertainty, approval/resource ask. Manager: work behavior to reinforce, monitor, and support. Team: how to use, human-owned checks, and where to raise issues.
9. Recommend the smallest next step the evidence and authority support: Revise, Pause, Stop, Continue, or Expand. State the condition and next evidence. A recommendation is not approval.

**Artifacts produced**

- `minimum-viable-loop`
- `case-replay-pack`
- `evaluation-results`
- `field-signal-log`
- `adoption-plan`
- `pilot-decision`

**Gate G3 — Pilot decision**

The evidence, baseline, safeguard signals, ownership, capacity, and decision authority are reviewed together. Continue means within the already authorized scope. Expand requires a separate approval by the authorized owner; pilot evidence alone does not grant it.

**Ceremonies — Build/eval review, pilot readout, and adoption check-in**

Use the organization's existing review forum when useful. The initiative lead may coordinate; the workflow owner remains accountable for process standards and outcomes; the sponsor joins when sponsorship, resources, barrier removal, or cross-functional approval is needed. Record evidence, decision, owner, conditions, and next checkpoint.

## D — Deliver, operate, and learn

**Purpose:** Transfer a separately authorized workflow into accountable operations, sustain it, and convert safe learning into reusable assets.

**Typical inputs**

- A pilot decision that supports transition and any required formal approvals.
- Validated operating responsibilities, technical support, escalation, monitoring, and maintenance arrangements.
- Known limits, test evidence, unresolved risks, and rollback/recovery needs.

**Work to perform**

1. Confirm operational acceptance: receiving owner, scope, supported users, human checks, approved data/access, technical reliability, support coverage, monitoring, incident response, rollback, and specialist approvals.
2. Prepare the day-2 plan: what is monitored, who reviews signals, how changes are controlled, how access is reviewed, how guidance stays current, and when use pauses or retires. Thresholds and cadence must be agreed, not invented.
3. Write a runbook for normal operation, exceptions, correction, escalation, outage/failure, evidence capture, recovery, and rollback. Link authoritative organizational procedures instead of recreating policy.
4. Complete the handoff record: trigger, transferred artifacts, recipient, next action, owner acceptance, known limits, decision authority, unresolved items, and support route.
5. Plan any expansion as a new bounded decision: evidence gate, affected workflow/users, dependencies, capacity, safeguards, required approvals, stop conditions, and baseline for the next scope.
6. Distill reusable patterns only when permitted: generic evaluation cases, prompts/instructions, safeguards, operational patterns, and lessons with provenance, version, reuse limits, and maintenance owner. Exclude client-specific or unapproved data.
7. Feed operational incidents, new evidence, and changes back to the stage that owns them. A material change to workflow, data, model, or user population may require revisiting I, E, or L.

**Artifacts produced**

- `production-readiness-review`
- `day-2-operations-plan`
- `runbook`
- `handoff-record`
- `expansion-roadmap`
- `asset-distillation-log`

**Gate G4 — Operational acceptance**

The receiving owner explicitly accepts named responsibilities, support and escalation routes, monitoring, human checks, maintenance, and outstanding conditions. If no operating owner or required approval is confirmed, record the gap and stop the transition.

**Ceremonies — Production readiness and operational handoff; operator learning debrief**

Readiness review verifies evidence and authority. Handoff is complete only when the receiving owner accepts. The debrief captures reusable learning and product feedback without transferring unapproved data or implying wider approval.

## Role operating map

Roles are functions, not fixed job titles. One person can fill more than one role, but each decision still needs one accountable owner. The table describes typical contributions; it does not assign authority in a particular organization.

| Role | Inputs they need | Outputs or decisions they contribute | Main stages |
|---|---|---|---|
| Executive sponsor | Business priority, value/evidence summary, cross-functional blockers, resource and approval requests | Direction, sponsorship, resource/barrier decisions, approvals reserved to the sponsor | F, L, D |
| AI initiative lead | Strategy context, stakeholder map, evidence, status, open decisions and handoffs | Coordinates work, prepares decision briefs, tracks evidence and escalations; does not substitute for accountable owners | All |
| Functional/department leader | Workflow impact, capacity, quality/risk evidence, proposed scope and operating burden | Functional outcome and capacity decisions; approval for workflow introduction/scale where authority is confirmed | F, L, D |
| Workflow owner | User walkthroughs, workflow/baseline evidence, design, exceptions, proposed changes | Process standards, acceptance/revision recommendation, operational ownership and monitoring | All |
| Technical administrator | Requested access/configuration, data/system boundary, approved solution requirements | Access/configuration actions within delegated authority; permission and change records | I, E, L, D |
| Enablement partner | Audience/stage, target behavior, observed barrier, workflow guidance and human checks | Practice materials, coaching, feedback loop, adoption support | F, L, D |
| Technical partner | Workflow and data terrain, requirements, architecture constraints, eval cases, incident signals | Technical design/reliability input, implementation support, diagnostics, maintenance plan | I, E, L, D |
| Governance partner | Use case, data, risk/control map, proposed workflow, evidence and intended change | Specialist interpretation and required review/approval within their remit; escalation advice | F, I, E, L, D |
| Intended users | Real work examples, scope, instructions, support path, AI output and review expectations | Workflow evidence, feedback, review/approval of their work where assigned, exceptions and usability signals | I, E, L, D |

### Decision and handoff contract

For each recurring decision, record **accountable owner**, **input roles**, **approval authority**, **scope of authority**, **escalation route**, and **evidence required**. If the authority is unknown, mark it Unresolved.

Every handoff must contain:

| Field | Required detail |
|---|---|
| Trigger | Event or condition that starts the transfer |
| Inputs | Evidence, request, context, prior decision, and limitations |
| Sender | Role that prepared the handoff |
| Recipient | Named role/person responsible for taking it forward |
| Next action | Specific action or decision expected |
| Decision authority | Who decides, who advises, who must approve |
| Due point | Timing/event only when agreed; otherwise Unresolved |
| Closure | What confirms receipt, decision, or completion |

A simple stage-level handoff pattern:

```mermaid
sequenceDiagram
    participant U as Intended users
    participant W as Workflow owner
    participant L as Initiative lead
    participant S as Sponsor or decision owner
    U->>W: Work examples, exceptions, review signals
    W->>L: Validated workflow evidence and recommendation
    L->>S: Decision brief, uncertainty, approval/resource ask
    S-->>L: Decision or request for more evidence
    L-->>W: Decision, conditions, and next action
```

This is a generic pattern. Replace roles with confirmed people and retain the actual authority boundary.

## Ceremonies and records

Ceremonies are decision/learning moments, not mandatory meetings at fixed intervals. Combine them for a small engagement. For each, record attendees by role, inputs reviewed, evidence and limitations, decisions, unresolved items, owner, and next action.

| Ceremony | Preparation | Questions to resolve | Record and handoff |
|---|---|---|---|
| Mission framing | Priority, candidate opportunities, initial roles | Which work and outcome matter? Who owns the decision? What evidence could change the priority? | Mission Brief, opportunity choice, decision map, evidence question |
| Reality capture | Workflow scope, sample cases, operator availability | What actually happens, including exceptions and judgment? What is fact vs explanation? | Operational Reality Map, evidence gaps, baseline work |
| Scope/evidence review | Current-state map, baseline, systems/data | Is the work understood enough to design? Which assumptions could change the decision? | G1 outcome, owner validation needed, next evidence |
| Intervention design review | Outcome signals, AI-human boundary, risks, ADR, eval cases | What can AI do, what must a human do, who approves, how can failure be detected/reversed? | Design decision, safeguards, G2 gaps/conditions |
| Build/eval review | Versioned loop and case results | What passed/failed? Were human checks followed? What claims does this evidence support? | Evaluation Results, revisions, stop/retest conditions |
| Pilot readout | Baseline, usage/work-change evidence, operator signals | Revise, Pause, Stop, Continue, or request Expand approval? What remains uncertain? | Pilot Decision, approval needed, next measurement |
| Adoption check-in | Adoption stage, barrier evidence, 30/60/90 plan | Is support matched to the observed barrier and stage? | Updated support action, evidence, owner, next checkpoint |
| Production readiness/handoff | Readiness review, operations plan, runbook | Is the receiving owner ready and authorized to accept? Are support/rollback routes real? | Handoff acceptance or blockers; transition does not proceed without required approval |
| Learning debrief | Reusable lessons and provenance | What can be reused safely? What must remain engagement-specific? | Asset Distillation Log, maintenance owner, reuse limits |

## Worked example: routine policyholder correspondence

This fictional example illustrates how to keep evidence, authority, and gaps separate.

- **Intended outcome:** routine correspondence is sent sooner after an approved claim decision while handlers continue to verify every detail and approve every letter.
- **Baseline:** median time from decision approval to sending is recorded as 2.4 business days.
- **Pilot signals:** 26 of 40 handlers used the drafting workflow more than once; reviewed drafts needed fewer wording revisions.
- **Time measure requiring reconciliation:** supplied materials describe the 18-to-11-minute drafting-time result using differing terms (sampled median drafting time versus mean/selection time). Preserve the numeric observation, but reconcile the exact metric, statistic, and method before publishing a stronger claim.
- **Evidence level:** Work Change is the strongest supported level in the supplied summary. The evidence does not establish earlier sending versus the 2.4-day baseline, nor does it prove every letter retained the required human verification and approval.
- **Next step selected for this example:** Continue within the current bounded pilot. Formal pilot limits, organizational continuation approval, named owners, dates, and authority for routine use or expansion remain unresolved.
- **Adoption:** 26 handlers repeated use, but embedding into normal work is not demonstrated. The primary barrier is undetermined. A proposed support action is to collect feedback from repeat users and those not known to have repeated use, without presuming why.
- **Decision discipline:** the pilot signal does not authorize expansion. Measure sending time and preserve human review, then make a separate decision through the authorized owner.

## Artifact index by stage

| Stage | Required working records |
|---|---|
| F | Mission Brief; Stakeholder and Decision Map; Opportunity Portfolio; Value Hypothesis |
| I | Operational Reality Map; Workflow Baseline; Evidence Ledger; System and Data Terrain |
| E | System Problem Frame; AI–Human Boundary; State, Action and Evidence Model; Governance and Risk Overlay; Architecture Decision Record; Eval Pack; POC Acceptance Contract |
| L | Minimum Viable Loop; Case Replay Pack; Evaluation Results; Operator Signal Log; Adoption Plan; Pilot Decision |
| D | Production Readiness Review; Day-2 Operations Plan; Runbook; Operational Handoff Record; Expansion Roadmap; Asset Distillation Log |

Use the [artifact template catalog](../../../templates/en/index.md) to create records. Use the [artifact flow](../artifact-flow.md) for the shorter stage-input/output map, [governance guide](governance.md) for escalation detail, [adoption guide](adoption.md) for support planning, and [workflow delivery guide](workflow-delivery.md) for design and evaluation detail.

[Spanish playbook](../../es/guides/playbook-fin-a-fin.md) · [F.I.E.L.D. method](../method.md)
