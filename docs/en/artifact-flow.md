# F.I.E.L.D. artifact flow: inputs, outputs, and handoffs

<!-- language-link -->
[Español](../es/flujo-artefactos.md)

**Status: Proposed.** The [stage contract](../../contracts/stages.json) and [artifact contract](../../contracts/artifacts.json) define which artifacts each stage produces. They do **not** define which artifacts each stage consumes. The input map below is derived from the [method](method.md) and from the prompts in each [artifact template](../../templates/en/index.md). It is guidance until the contracts are reviewed; it does not make any stage mandatory or turn any artifact into an approval.

F.I.E.L.D. is non-linear. A stage may be skipped only with a recorded rationale and evidence that its exit conditions are already met. When a stage is skipped, the inputs it would have produced must still exist, or remain explicitly Unresolved.

## Where artifacts live and how the agent reads them

Initialization creates **templates and workspace records**, not completed stage artifacts.

| Path in the initialized workspace | What it contains | How it is used |
|---|---|---|
| `.field/templates/<stage-template>.md` | Reusable blank templates, grouped by F.I.E.L.D. stage | The agent reads the relevant template when drafting an artifact |
| `.field/contracts/artifacts.json` and `.field/contracts/stages.json` | Stable artifact IDs, stage mapping, and proposed contracts | The agent checks the artifact ID and which stage owns it |
| `.field/artifacts/<artifact-id>.md` | The engagement's working artifact documents | The agent creates a file from the relevant template, then revises that file as evidence changes |
| `.field/evidence.md`, `.field/decisions.md` | Cross-cutting evidence and decision records | The agent reads relevant entries and adds traceable updates |
| `.field/confirmations.md` | Who confirmed which artifact or handoff, when, and its fingerprint | Created by the first `field confirm` |
| `.field/session.json` and `.field/session-handoff.md` | Current bounded task and session history | `field resume .` reconstructs the session and points to the latest handoff |

Use the stable contract ID as the filename, for example `.field/artifacts/mission-brief.md` or `.field/artifacts/workflow-baseline.md`. Keep one current working document per artifact ID; update it in place and preserve its version and status metadata. The artifact's status does not imply human validation or approval.

### Document lifecycle and confirmation

Each artifact is one Markdown file. The agent or a person edits it; the CLI only creates it and records facts about it.

| Step | Command | What changes |
|---|---|---|
| Create | `field artifact mission-brief` | A draft appears in `.field/artifacts/`, copied from the template |
| Skip instead | `field skip mission-brief --by "NAME" --reason "TEXT"` | The agreement is recorded; no file is created and it stops counting as missing |
| Fill in | The agent or a person edits the file | `field check` stops reporting unfilled template fields |
| Confirm | `field confirm mission-brief --by "NAME"` | A confirmation is recorded; the file itself is not modified |
| Hand off | `field handoff --artifact mission-brief ...` | The handoff stores a fingerprint of the file as it was delivered |
| Receive | `field confirm handoff --by "NAME"` | The person taking over confirms they received the latest handoff |
| Decide | `field gate G0 ...` | The decision stores the fingerprints of the artifacts it was based on |
| Change later | Edit the same file | `field check` and `field resume` report that it changed since it was confirmed or decided on |

A fingerprint is the SHA-256 hash of the file's text. Any edit produces a different one, so the confirmation stops applying until someone confirms the new content. Confirmations are stored in `.field/session.json` and, in readable form, in `.field/confirmations.md`. `field resume` and `field confirm handoff` also report artifacts that changed or were deleted after the latest handoff, and edits to the recorded part of `session-handoff.md`. Adding text at the end of that file is allowed. Workspaces created by v0.1.0 also contain `.field/handoffs.md`; the CLI never writes it, and you can delete it if it is empty, after running `field upgrade`.

The artifact's `Status` line is a label written by its author; the confirmation record shows who accepted which content.

**A confirmation is not a digital signature.** The CLI records the name it is given and cannot verify identity or authority, and anyone who can edit the workspace can edit these records. It is also not a gate approval. For verifiable authorship, keep the workspace in Git and use signed commits and reviews. Git also keeps previous versions: F.I.E.L.D. stores only the current file and its fingerprints.

### Read and write cycle

1. The runtime-specific instruction file or skill directs the agent to the F.I.E.L.D. coordinator in `.field/coordinator.md`.
2. The agent runs `field resume .` from the workspace root. The CLI prints the engagement/session context, shared records, latest handoff, and an inventory of artifact file paths. It does **not** inject every artifact's full text into the conversation.
3. Based on the requested task and current stage, the agent opens the relevant existing artifact files, plus the needed template and contract. It should not read or regenerate unrelated artifacts.
4. The agent drafts or updates `.field/artifacts/<artifact-id>.md`, using sourced claims and the template metadata. If essential input is missing, it asks and waits instead of fabricating content.
5. The agent records changed artifact paths, evidence references, decisions, blockers, and one next action in the session handoff. On the next session, the agent repeats the read cycle and opens the artifacts relevant to that next task.

```mermaid
flowchart TD
    A["Runtime skill or instructions"] --> B["Coordinator and field resume"]
    B --> C["Artifact path inventory"]
    C --> D["Agent reads relevant artifact, evidence, contract, and template"]
    D --> E["Create or update .field/artifacts/<id>.md"]
    E --> F["Handoff records changed path and next action"]
    F --> B
```

This convention clarifies storage for the current starter. The artifact-flow map below remains proposed until its contract is reviewed; it is guidance for routing and reading, not an automatic approval gate.

## Overview

```mermaid
flowchart LR
    REQ["Request and supplied context"] --> F
    subgraph F["F · Frame the mission"]
        MB["mission-brief"]
        SDM["stakeholder-decision-map"]
        OP["opportunity-portfolio"]
        VH["value-hypothesis"]
    end
    subgraph I["I · Investigate the work"]
        ORM["operational-reality-map"]
        WB["workflow-baseline"]
        EL["evidence-ledger"]
        SDT["system-data-terrain"]
    end
    subgraph E["E · Engineer the intervention"]
        SPF["system-problem-frame"]
        AHB["ai-human-boundary"]
        SAE["state-action-evidence-model"]
        GRO["governance-risk-overlay"]
        ADR["architecture-decision-record"]
        EP["eval-pack"]
        PAC["poc-acceptance-contract"]
    end
    subgraph L["L · Launch a bounded loop"]
        MVL["minimum-viable-loop"]
        CRP["case-replay-pack"]
        ER["evaluation-results"]
        FSL["field-signal-log"]
        AP["adoption-plan"]
        PD["pilot-decision"]
    end
    subgraph D["D · Deliver, operate and learn"]
        PRR["production-readiness-review"]
        D2["day-2-operations-plan"]
        RB["runbook"]
        HR["handoff-record"]
        XR["expansion-roadmap"]
        ADL["asset-distillation-log"]
    end
    F -- "G0 Mission fit" --> I
    I -- "G1 Reality sufficiency" --> E
    E -- "G2 Build-ready" --> L
    L -- "G3 Pilot decision" --> D
    D -- "G4 Operational acceptance" --> OUT["Operating owner"]
    XR -. "next scope" .-> F
    ADL -. "reusable assets" .-> F
```

`stakeholder-decision-map` and `evidence-ledger` are cross-stage records. Every later stage reads them to find owners and to trace claims, and updates them when new owners or evidence appear.

## Stage-by-stage map

Each table lists the artifacts a stage consumes, why it consumes them (from the template prompts), and what the stage produces.

### F — Frame the mission (gate G0: Mission fit)

| Inputs | Used for |
|---|---|
| Request and context supplied by the user or organization | Business priority, affected operators, decision to inform |
| `expansion-roadmap` and `asset-distillation-log` from an earlier engagement, if any | Candidate opportunities and reusable assets |

**Produces:** `mission-brief`, `stakeholder-decision-map`, `opportunity-portfolio`, `value-hypothesis`.
**Gate G0 asks:** do a specific opportunity, an accountable business owner, and an answerable evidence question exist?

### I — Investigate the work (gate G1: Reality sufficiency)

| Inputs | Used for |
|---|---|
| `mission-brief` | Bound the workflow start and end; the evidence question to answer |
| `opportunity-portfolio` | The selected (First) opportunity to investigate |
| `stakeholder-decision-map` | Operators and owners to observe and consult |
| `value-hypothesis` | The measure, population, and comparison point that `workflow-baseline` must capture |

**Produces:** `operational-reality-map`, `workflow-baseline`, `evidence-ledger`, `system-data-terrain`.
**Gate G1 asks:** are the scope and important workflow claims supported, and are material evidence gaps visible?

### E — Engineer the intervention (gate G2: Build-ready)

| Inputs | Used for |
|---|---|
| `operational-reality-map` | Observed friction for `system-problem-frame`; workflow steps for `ai-human-boundary` |
| `evidence-ledger` | Evidence basis for every design claim |
| `system-data-terrain` | Constraints for `architecture-decision-record`; data and access boundaries for `state-action-evidence-model` and `governance-risk-overlay` |
| `stakeholder-decision-map` | Owners, approvals, and escalation routes for `governance-risk-overlay` and `poc-acceptance-contract` |
| `workflow-baseline`, `value-hypothesis` | Acceptance measures in `poc-acceptance-contract`; expected outcomes in `eval-pack` |

**Produces:** `system-problem-frame`, `ai-human-boundary`, `state-action-evidence-model`, `governance-risk-overlay`, `architecture-decision-record`, `eval-pack`, `poc-acceptance-contract`.
**Gate G2 asks:** are scope, owners, safeguards, test cases, acceptance criteria, and unresolved conditions explicit?

### L — Launch a bounded loop (gate G3: Pilot decision)

| Inputs | Used for |
|---|---|
| `poc-acceptance-contract` | Pilot scope, users, permitted data, acceptance measures, stop conditions |
| `value-hypothesis` | What `minimum-viable-loop` must test |
| `ai-human-boundary`, `architecture-decision-record` | The AI step, the human review, and how the loop is built |
| `governance-risk-overlay`, `state-action-evidence-model` | Safeguards, logging, and rollback inside the loop |
| `eval-pack` | Versioned cases for `case-replay-pack` and criteria for `evaluation-results` |
| `workflow-baseline` | The comparison point for `pilot-decision` |
| `stakeholder-decision-map` | The decision owner and approvals for `pilot-decision` |

**Produces:** `minimum-viable-loop`, `case-replay-pack`, `evaluation-results`, `field-signal-log`, `adoption-plan`, `pilot-decision`.
**Gate G3 asks:** the workflow owner reviews the evidence and recommends Revise, Pause, Stop, Continue, or Expand. Expansion requires approval.

### D — Deliver, operate and learn (gate G4: Operational acceptance)

| Inputs | Used for |
|---|---|
| `pilot-decision` | The approved direction and its conditions |
| `evaluation-results`, `field-signal-log` | Known failures, limits, and operator signals for readiness and the runbook |
| `minimum-viable-loop`, `state-action-evidence-model` | Normal operation, exception paths, audit trail, and rollback steps |
| `governance-risk-overlay` | Controls and residual risks to review in `production-readiness-review` |
| `adoption-plan` | Support model and operating rhythm for `day-2-operations-plan` |
| `stakeholder-decision-map` | The receiving owner and the support and escalation routes |

**Produces:** `production-readiness-review`, `day-2-operations-plan`, `runbook`, `handoff-record`, `expansion-roadmap`, `asset-distillation-log`.
**Gate G4 asks:** has the operating owner accepted responsibilities, support routes, monitoring, and escalation?

## What a handoff carries

F.I.E.L.D. uses three levels of handoff. None of them is an approval.

| Level | When | Recorded in | Content |
|---|---|---|---|
| Session handoff | End of each agent or human work session | `field handoff` writes `.field/session.json` and `.field/session-handoff.md` | Stage/gate, bounded task, status, task and decision owners, expected artifact IDs, completed work, changed files, evidence references, decisions, blockers, verification criteria, one next action |
| Gate handoff | A stage's outputs are ready for its gate decision | The artifacts' "Review and handoff" sections and a ceremony record | Trigger, inputs (the stage's artifacts and evidence), recipient, next action (the gate decision requested), decision authority |
| Operational handoff | Transfer to the operating owner in stage D | `handoff-record` | Transferred artifacts, known limitations, support route, unresolved items, and explicit receiving-owner acceptance |

```mermaid
sequenceDiagram
    participant A as Agent or team
    participant R as .field records
    participant O as Named decision owner
    A->>R: field resume (read state, evidence, last handoff)
    A->>A: One bounded task for the current stage
    A->>R: Update artifact draft and evidence-ledger
    A->>R: field handoff (status, artifacts, evidence, next action)
    alt Gate decision needed
        R-->>O: Gate handoff: inputs, evidence, decision requested
        O-->>R: Decision recorded by the owner
    else More work in this stage
        R-->>A: Next session resumes from the records
    end
```

Use `--status waiting_for_human` and `--decision-owner` when a gate decision is needed. Use `--artifact` with the contract IDs above so that the next session knows which outputs are in progress.

[Method](method.md) · [Ceremonies](ceremonies.md) · [Governance guide](guides/governance.md) · [Harness](harness.md) · [Design references and methodology source](references.md)
