# Workflow design, testing and delivery — F.I.E.L.D.

[Spanish version](../../es/guides/diseno-entrega.md) · [Artifact templates](../../../templates/en/index.md)

Start with the work and intended outcome, not a selected tool. Keep the scope bounded and make evidence, human responsibility, and operational ownership visible before build or wider use.

## 1. Set workflow scope

Name the work included, people affected, intended outcome, trigger/start, end point, and work out of scope. Confirm the scope with the workflow owner and operators where possible.

## 2. Map the current workflow

Follow the work from its starting event. Record:

- inputs and source systems;
- actual steps and handoffs;
- delay, repetition, rework, and other friction;
- exceptions and points where human judgment is needed;
- current owner and evidence for material claims.

Friction signals a question to investigate; it does not prove that AI is the right response. It may indicate a process or system issue that should be addressed directly.

Template: [Operational Reality Map](../../../templates/en/I-investigate.md#operational-reality-map).

## 3. Define the better outcome and safeguards

Describe the observable work improvement before deciding how AI contributes. Define success signals, failure signals, and safeguards. Connect the outcome to the baseline and identify how it will be observed. Label estimates and open measurement gaps.

## 4. Make AI and human boundaries explicit

For every step, choose a responsibility pattern:

- **AI completes:** bounded, repeatable work with clear inputs/outputs and observable, recoverable errors.
- **AI supports with human review or approval:** AI prepares or flags work; a named person checks it and decides whether it proceeds.
- **Person completes:** work requiring judgment, accountability, or a decision that remains human-owned.

Specify who verifies details, who approves the output, what cases must be referred, and how exceptions are escalated. A plausible AI output does not waive required human review. People remain accountable for the work outcome.

Template: [AI–Human Boundary](../../../templates/en/E-engineer.md#ai-human-boundary).

## 5. Define requirements and representative evaluation

Turn the design into observable requirements. Build representative routine, edge, and exception cases from authorized or synthetic inputs. Define expected behavior, scoring criteria, severity, human reviewer, and stop conditions before interpreting results.

Record results, failures, limitations, and evidence level. Missing or contradictory evidence is a gap, not a pass.

Templates: [Eval Pack](../../../templates/en/E-engineer.md#eval-pack), [Case Replay Pack](../../../templates/en/L-launch.md#case-replay-pack), and [Evaluation Results](../../../templates/en/L-launch.md#evaluation-results).

## 6. Decide whether the design is build-ready

Bring scope, owners, workflow map, better outcome, AI-human boundary, safeguards, requirements, test cases, evidence needs, assumptions, and unresolved decisions into one record. Recommend **ready to define/build**, **revise first**, or **not ready**, and state what evidence or decision would change the recommendation. Readiness is not approval to deploy.

Template: [POC Acceptance Contract](../../../templates/en/E-engineer.md#poc-acceptance-contract).

## 7. Run a bounded pilot and decide

Keep pilot scope and authority explicit. Compare results with the baseline, collect operator signals, and preserve human checks. The accountable owner recommends Revise, Pause, Stop, Continue, or Expand; expansion requires required approvals.

## 8. Prepare operation and handoff

Before routine use, record operational owner acceptance, support route, monitoring, maintenance, incident response, escalation, rollback, access review, and retirement conditions. A handoff names trigger, inputs, recipient, next action, and decision authority. Preserve only reusable assets whose provenance and permission allow reuse.

Templates: [Production Readiness Review](../../../templates/en/D-deliver.md#production-readiness-review), [Day-2 Operations Plan](../../../templates/en/D-deliver.md#day-2-operations-plan), [Runbook](../../../templates/en/D-deliver.md#runbook), and [Operational Handoff Record](../../../templates/en/D-deliver.md#handoff-record).
