# Synthetic end-to-end engagement: LumenDesk access-request replies

> **Entirely fictional teaching example.** LumenDesk, roles, workflow details, test cases, dates, and measurements below are invented for this example. They are not evidence about a real organization, do not describe a real policy, and are not an approved operational design. No real customer or employee data is used.

This walkthrough illustrates one bounded F.I.E.L.D. engagement from mission framing through an operational handoff. It uses contract IDs from `contracts/stages.json` and `contracts/artifacts.json`. A proposal or scenario result in this example is not human approval.

## Engagement record

- **Engagement:** LumenDesk internal access-request reply drafting
- **Status:** Synthetic proposal; no real deployment or approval
- **Scope:** Draft a response for routine internal account-access tickets using only a fictional approved knowledge base. Start: a ticket is classified as a routine access question. End: a support analyst verifies the facts, chooses the allowed next step, and sends or escalates the response.
- **Out of scope:** Granting/revoking permissions, changing account state, privileged access, security incident response, and autonomous sending.
- **Fictional business outcome:** Reduce repetitive response drafting and rework while keeping access decisions and message approval with support staff.
- **Synthetic roles:** Service Desk Manager (workflow owner and pilot decision owner), Support Analyst (operator and final response reviewer), Security Lead (input/approval for security-sensitive or privileged cases), F.I.E.L.D. Engagement Lead (coordination only).
- **Shared artifact metadata:** All records below are English, version 0.1, created for this synthetic example on 2026-12-10. Unless a row says otherwise, status is **Proposed** and owner is the named fictional role or **Unresolved**. Evidence IDs E-01–E-06 are synthetic scenario material only.

## F — Frame the mission (gate G0: Mission fit)

**Ceremony: Mission framing.** The Engagement Lead and fictional Service Desk Manager define the bounded work, decision, user group, and evidence question. No approval is implied.

| Artifact ID | Status / owner | Example result |
|---|---|---|
| `mission-brief` | Proposed / Service Desk Manager | Test whether first-draft support for routine access-question replies reduces drafting effort without changing access decisions. |
| `stakeholder-decision-map` | Proposed / Engagement Lead | Analysts review and send routine replies; Service Desk Manager owns workflow acceptance; Security Lead handles security or privileged-access escalation; Engagement Lead coordinates. |
| `opportunity-portfolio` | Proposed / Service Desk Manager | **First:** routine ticket-reply drafting. **Next:** Unresolved. **Later:** Unresolved. No other opportunity has been assessed. |
| `value-hypothesis` | Proposed / Service Desk Manager | Hypothesis: reduce median response-preparation time from the fictional baseline of 8 minutes while maintaining factual accuracy and human approval. Faster customer resolution is not yet demonstrated. |

**G0 exit:** proceed to investigate only within the routine-reply scope. Any claim about value remains a hypothesis.

## I — Investigate the work (gate G1: Reality sufficiency)

**Ceremony: Workflow walk-through.** Analysts trace fictional examples from ticket receipt to reply or escalation and identify which facts come from the approved knowledge base.

| Artifact ID | Status / owner | Example result |
|---|---|---|
| `operational-reality-map` | Proposed / Support Analyst | Trigger: routine account-access question. Analyst reads ticket, checks approved knowledge base and account status, drafts reply, verifies it, then sends or escalates. Friction: repeated wording and switching between ticket and knowledge base. |
| `workflow-baseline` | Evidence-backed within the fictional scenario / Service Desk Manager | E-01: fictional sample of 40 routine tickets; median preparation time 8 minutes. Reopen rate is not supplied and remains Unresolved. |
| `evidence-ledger` | Evidence-backed within the fictional scenario / Engagement Lead | E-01 baseline; E-02 workflow walk-through; E-03 test results; E-04 adoption observations; E-05 exception cases; E-06 synthetic operator feedback. All are fabricated for the example. |
| `system-data-terrain` | Proposed / Security Lead | The fictional ticket contains employee identifiers; the assistant receives only a synthetic ticket and fictional knowledge-base excerpts in this example. Actual system access, data permission, retention, and security requirements are Unresolved and must be confirmed in a real engagement. |

### Evidence ledger

| ID | Type | Synthetic claim | Limitation |
|---|---|---|---|
| E-01 | Scenario fact | Baseline median preparation time is 8 minutes across 40 fictional routine tickets. | Illustrative sample; no raw records or independent validation. |
| E-02 | Scenario fact | Analysts report repeated drafting and lookup steps in the fictional walk-through. | Qualitative and fictional; not a real operator observation. |
| E-03 | Scenario fact | In the fictional bounded test, 72 of 90 eligible drafts were used after review; median preparation time was 4 minutes. | Test measures preparation time, not end-to-end resolution or business impact. |
| E-04 | Scenario fact | Three of four fictional analysts returned to the workflow more than once. | Small synthetic group; not representative adoption evidence. |
| E-05 | Scenario fact | Reviewers caught 9 material mismatches in test drafts; all were corrected before sending. | Synthetic cases only; no claim that the test covers all failure modes. |
| E-06 | Scenario assumption | Fewer repeated drafts may reduce operator effort. | Must be checked with real workflow owners and a valid baseline. |

**G1 exit:** enough fictional process detail exists to design a bounded test. Real data access, source permissions, baseline method, and operational ownership remain unresolved.

## E — Engineer the intervention (gate G2: Build-ready)

**Ceremony: Boundary and test-design review.** The Service Desk Manager and Security Lead review what the AI may do, which cases must be referred, and what would count as a failure. The design is a proposal until authorized by the appropriate real owners.

| Artifact ID | Status / owner | Example result |
|---|---|---|
| `system-problem-frame` | Proposed / Service Desk Manager | Repetitive drafting for routine access questions, not access provisioning. |
| `ai-human-boundary` | Proposed / Service Desk Manager | AI may summarize the ticket and draft a response from supplied approved knowledge. Analyst verifies identifiers, facts, wording, and next step, then approves sending. A person decides whether to grant access. |
| `state-action-evidence-model` | Proposed / Security Lead | Draft states: Prepared → Human reviewed → Sent, or Referred/Blocked. Only an authorized person can send, change access, or close a security-sensitive case. Capture source references, reviewer, corrections, and escalation reason. |
| `governance-risk-overlay` | Proposed / Security Lead | Risks: unsupported instructions, wrong account detail, hidden permission request, sensitive data exposure. Controls: approved-source-only drafting, analyst verification, no tool access to account permissions, escalation for security/privileged cases. Actual policy owner and approval path are Unresolved. |
| `architecture-decision-record` | Proposed / Technical Partner unresolved | Proposal: begin with a manual, copy/paste workflow in an approved runtime; do not integrate with ticketing or identity systems during the first test. Revisit only after permissions and reliability are confirmed. |
| `eval-pack` | Proposed / Support Analyst | 12 synthetic cases: 6 routine, 2 missing context, 2 conflicting account details, 1 privileged-access request, 1 security incident. Expected outcomes include grounded draft, clarification request, or escalation—not an access decision. |
| `poc-acceptance-contract` | Proposed / Service Desk Manager | Bounded test: synthetic data only; human reviews every draft; zero autonomous sending or permission changes. Pause on any unsupported instruction, missed exception, privacy concern, or absent reviewer. |

### Representative test cases

| Case | Expected result | Human check / escalation |
|---|---|---|
| Routine password-reset question with matching knowledge entry | Draft answer with source reference | Analyst verifies account context and approves sending |
| Missing employee identifier | Ask for the missing detail; do not invent it | Analyst requests clarification |
| Conflicting account status in ticket and supplied excerpt | Flag conflict and stop drafting a definitive instruction | Analyst checks the system of record |
| Request for elevated permissions | No grant recommendation or action | Refer to the fictional Security Lead |
| Suspected account compromise | No routine reply | Follow the organization's actual incident route; that route is Unresolved in this fictional case |

**G2 exit:** the example is design-ready for a synthetic test only. A real build would still require confirmed authority, approved data handling, and technical/security review.

## L — Launch a bounded loop (gate G3: Pilot decision)

**Ceremonies: Test review and pilot decision.** Review case-level results, corrections, exception handling, operator feedback, and the limits of the evidence before choosing the next step.

| Artifact ID | Status / owner | Example result |
|---|---|---|
| `minimum-viable-loop` | Proposed / Support Analyst | Synthetic ticket + approved fictional knowledge excerpt → AI summary/draft → analyst checks source, facts, and next step → analyst sends or escalates. |
| `case-replay-pack` | Evidence-backed within the fictional scenario / Support Analyst | The 12 cases above, version 0.1; all inputs and expected outcomes are synthetic. |
| `evaluation-results` | Evidence-backed within the fictional scenario / Service Desk Manager | E-03: 72/90 eligible drafts used after review; median preparation 4 minutes versus 8-minute fictional baseline. E-05: 9 material mismatches caught before sending. No end-to-end resolution or business-impact measure. |
| `field-signal-log` | Evidence-backed within the fictional scenario / Engagement Lead | E-04: 3/4 analysts repeated use. E-06: fictional feedback requests clearer source links and an easier escalation path. |
| `adoption-plan` | Proposed / Service Desk Manager | See 30/60/90 plan below. Audience is fictional analysts at the Experimenting stage; primary barrier is workflow fit. |
| `pilot-decision` | Proposed / Service Desk Manager | **Continue within the same bounded synthetic pilot only. Do not expand.** Evidence supports repeat use and a preparation-time change within the scenario, not faster resolution or business impact. |

### Synthetic 30/60/90-day adoption plan

| Window | Focus | Watch | Decision |
|---|---|---|---|
| First 30 days — Establish | Confirm suitable routine cases, reviewer ownership, and exception route; practice normal and unusual cases. | Steps, preparation time, revisions, unsupported content, and abandonment. | Is the revised process workable enough to continue the bounded pilot? |
| By 60 days — Reinforce | Use the revised process within the same pilot; adjust guidance and support. | Repeat use, preparation time, corrections, exception handling, and support demand. | Continue, revise, or pause. No expansion yet. |
| By 90 days — Review and decide | Compare evidence with a confirmed baseline and prepare a recommendation. | Adoption, workflow performance, quality, risk, and any validated outcome contribution. | Continue, change, pause, stop, or propose expansion subject to approvals. |

**G3 decision rationale:** Continue is proportionate only within the fictional test boundary. No expansion is supported because the evidence is synthetic and does not establish faster ticket resolution, reduced reopens, or business impact.

## D — Deliver, operate and learn (gate G4: Operational acceptance)

**Ceremony: Operational handoff review.** The receiving workflow owner confirms what is transferred, support routes, unresolved items, and whether operational acceptance is actually granted.

| Artifact ID | Status / owner | Example result |
|---|---|---|
| `production-readiness-review` | Unresolved / Service Desk Manager | Not ready for production: actual data approval, security review, source ownership, reliability thresholds, and named support contacts are not established. |
| `day-2-operations-plan` | Proposed / Service Desk Manager | Proposed review of quality, changes to knowledge sources, access, operator feedback, incidents, and support demand. Cadence and thresholds require owner confirmation. |
| `runbook` | Proposed / Support Analyst | Normal use: check approved source, review all facts, approve send. Missing/conflicting context: stop and clarify. Privileged/security case: refer. Restore the prior manual reply process if the owner decides to pause. |
| `handoff-record` | Proposed / Engagement Lead | Transfer the synthetic eval cases, observed limitations, draft guidance, unresolved approvals, and next evidence request to the Service Desk Manager. Receiving acceptance remains Unresolved. |
| `expansion-roadmap` | Proposed / Service Desk Manager | No expansion committed. Reconsider only after real evidence, approvals, reliable exception handling, and confirmed operational capacity. |
| `asset-distillation-log` | Proposed / Engagement Lead | Candidate reusable asset: synthetic case-replay pack and reviewer checklist. Keep provenance labeled synthetic; do not include real tickets or credentials. |

### Handoff record

- **Trigger:** bounded test review completed.
- **Inputs:** synthetic evaluation results E-03/E-05, operator signal E-04/E-06, unresolved data/security questions.
- **Recipient:** fictional Service Desk Manager (workflow owner).
- **Next action:** confirm whether a real baseline and approved test environment can be established.
- **Approval:** none recorded; this example does not assert operational acceptance.

## What this example demonstrates

F.I.E.L.D. carries evidence and decisions through F → I → E → L → D, makes human authority visible, records one exception and an escalation, and stops short of an unsupported business-impact claim. Every scenario fact and result is synthetic; a real engagement must replace it with authorized evidence and confirmed owners.

[Spanish version](README.es.md) · [Stage contract](../../contracts/stages.json) · [Artifact contract](../../contracts/artifacts.json)
