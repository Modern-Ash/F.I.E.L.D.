# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

F.I.E.L.D. is the project's styled name. Use the dotted form in prose to distinguish it from the generic word “field.”

F.I.E.L.D. is a modular delivery kit for forward-deployed teams working from a real operating problem to a measured, supported AI-enabled workflow.

## How F.I.E.L.D. works

### Stages and gates

Five stages, each closed by a gate that a named human owner decides. The flow is non-linear: work can loop back, and a stage can be skipped only with a recorded rationale. See [Method](docs/en/method.md).

```mermaid
flowchart LR
    F["F · Frame the mission"] --> G0{"G0<br/>Mission fit"}
    G0 -- go --> I["I · Investigate the work"] --> G1{"G1<br/>Reality sufficiency"}
    G1 -- go --> E["E · Engineer the intervention"] --> G2{"G2<br/>Build-ready"}
    G2 -- go --> L["L · Launch a bounded loop"] --> G3{"G3<br/>Pilot decision"}
    G3 -- "Continue / Expand*" --> D["D · Deliver, operate and learn"] --> G4{"G4<br/>Operational acceptance"}
    G4 -- accepted --> OP(["Operated by the receiving owner"])
    G0 -. revise .-> F
    G1 -. "gaps found" .-> I
    G2 -. revise .-> E
    G3 -. "Revise / Pause / Stop" .-> E
    D -. "expansion-roadmap" .-> F
```

\* Expansion requires approval. A gate outcome is recorded only when the accountable owner confirms it.

### Artifacts per stage

Each stage produces artifacts with stable contract IDs ([artifact contract](contracts/artifacts.json), [templates](templates/en/index.md)). For the inputs each stage consumes and what each handoff carries, see [Artifact flow](docs/en/artifact-flow.md).

```mermaid
mindmap
  root((F.I.E.L.D.))
    F · Frame
      mission-brief
      stakeholder-decision-map
      opportunity-portfolio
      value-hypothesis
    I · Investigate
      operational-reality-map
      workflow-baseline
      evidence-ledger
      system-data-terrain
    E · Engineer
      system-problem-frame
      ai-human-boundary
      state-action-evidence-model
      governance-risk-overlay
      architecture-decision-record
      eval-pack
      poc-acceptance-contract
    L · Launch
      minimum-viable-loop
      case-replay-pack
      evaluation-results
      field-signal-log
      adoption-plan
      pilot-decision
    D · Deliver
      production-readiness-review
      day-2-operations-plan
      runbook
      handoff-record
      expansion-roadmap
      asset-distillation-log
```

### Stakeholders and decision authority

Typical roles from the [governance guide](docs/en/guides/governance.md). Record the actual people in `stakeholder-decision-map`. Never infer authority from a job title; unknown owners stay Unresolved.

```mermaid
flowchart TB
    subgraph Decide["Decide or accept"]
        BO["Accountable business owner<br/>(sponsor or functional leader)"]
        WO["Workflow owner"]
        FL["Functional leader"]
        RO["Receiving operating owner"]
    end
    subgraph Input["Provide input and evidence"]
        AIL["AI initiative lead<br/>(coordinates)"]
        US["Intended users / operators"]
        TP["Technical partner"]
        TA["Technical administrator"]
        GP["Governance partner"]
        EN["Enablement partner"]
    end
    BO --> G0{"G0"}
    SDM["Owner named in<br/>stakeholder-decision-map"] --> G1{"G1"}
    SDM --> G2{"G2"}
    WO -- recommends --> G3{"G3"}
    FL -- "approves expansion" --> G3
    RO -- accepts --> G4{"G4"}
    US -. "operational evidence" .-> AIL
    TP -. design and reliability .-> AIL
    TA -. access and configuration .-> AIL
    GP -. "risk, privacy, policy" .-> AIL
    EN -. "adoption support" .-> AIL
    AIL -. "evidence and handoffs" .-> SDM
```

### Working session lifecycle

Agents and people work one bounded task at a time. State lives in `.field/`, not in chat history, so any fresh session can resume. See [Harness](docs/en/harness.md).

```mermaid
flowchart TD
    A["field init or field resume"] --> B["Orient: FIELD.md, session, evidence, last handoff"]
    B --> C["Route one bounded task in the current stage"]
    C --> D["Execute with explicit inputs and authority"]
    D --> E["Verify against criteria and evidence<br/>(optional field evaluate)"]
    E --> F["field handoff: persist state and one next action"]
    F --> G{"Human decision needed?"}
    G -- yes --> H["waiting_for_human: named owner decides"]
    G -- no --> B
    H --> B
```

## Documentation

- [Install the command](docs/en/installation.md)

English is canonical; Spanish is maintained in parallel.

- [English documentation](docs/en/README.md)
- [Documentación en español](docs/es/README.md)
- [Spanish project overview](README.es.md)

## Starter

The interactive starter asks for a documentation language and agent runtime, then creates a F.I.E.L.D. engagement workspace with runtime-specific instructions and shared .field records.

See [Starter guide](starter/README.md).

## Inspiration and attribution

F.I.E.L.D. is independent. It adapts ideas from published research and public examples:

- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
- [GitHub Spec Kit](https://github.com/github/spec-kit) for its CLI-based project initialization, agent integration selection, and reusable installer/workflow model
- [FDEOps](https://github.com/suboss87/FDEOps)
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os)

See [Design references](docs/en/references.md) for attribution and the specific concepts adapted. F.I.E.L.D. is not affiliated with or endorsed by those sources.

## Status

Working scaffold. The local CLI supports workspace initialization, status, doctor, resume, handoff, evidence evaluation, and repository validation. Stage and artifact contracts remain proposals. `field init` installs the selected runtime's instruction entrypoint plus its documented native skill/agent files; compatibility remains `manual_smoke_required` (see the [smoke-test record](docs/en/runtime-smoke-record.md)).
