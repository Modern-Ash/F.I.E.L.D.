# F.I.E.L.D. harness architecture

**Status: Implemented in the local CLI; runtime-native adapter coverage remains tracked separately.** The CLI supports init, status, doctor, resume, handoff, evaluate, and validate. Stage and artifact contracts remain proposed until reviewed.

## Design goals

- Carry an engagement across fresh agent sessions using project files, not chat history.
- Give one selected agent runtime a portable F.I.E.L.D. method and one bounded task at a time.
- Keep evidence, decisions, authority, and unresolved questions visible.
- Make local operations useful without F.I.E.L.D. calling a model API or storing provider credentials.
- Stop at missing essential information or a decision that belongs to a named human owner.

## Component boundaries

| Component | Owns | Does not own |
|---|---|---|
| F.I.E.L.D. core | Stage and artifact contracts, instructions, templates, lifecycle rules, and validation criteria | Business approval, provider credentials, or execution of a model |
| Runtime adapter | Native skill, agent, command, or documented instruction-file fallback for the selected runtime | The canonical method or durable project record |
| F.I.E.L.D. CLI and scripts | Initialize a workspace; inspect, validate, and update local engagement state; prepare handoffs | Model/provider selection, API calls, or approval decisions |
| Model/provider | Capabilities and execution configured by the user inside the selected runtime | F.I.E.L.D.'s source of truth or organizational decision rights |
| Human owners | Supply context, validate work, accept operational responsibility, and make decisions within their authority | Automated completion inferred by the harness |
| Optional planner/evaluator | Break down complex work or independently assess evidence against explicit criteria | Approval, owner acceptance, or a required multi-agent pattern |

The workspace under `.field/` is the durable source of engagement state. The agent conversation is temporary working context. A runtime adapter points the agent to F.I.E.L.D. instructions and workspace records; it should remain thin and should not fork the method.

## Lifecycle

```mermaid
flowchart TD
    A["Initialize or resume"] --> B["Orient from FIELD.md and .field records"]
    B --> C["Route one bounded task"]
    C --> D["Execute with explicit inputs and authority"]
    D --> E["Verify against criteria and evidence"]
    E --> F["Persist changes and prepare handoff"]
    F --> G{"Human decision or more work?"}
    G -->|"Decision required"| H["Wait for named owner"]
    G -->|"Continue"| B
```

| Step | Inputs | Action | Durable output | Boundary and recovery |
|---|---|---|---|---|
| Initialize | Target directory, locale, runtime, engagement name | Inspect conflicts, then create the selected F.I.E.L.D. workspace | F.I.E.L.D. instructions, localized templates, `.field/` records, manifest | Report conflicts before writing; do not silently overwrite |
| Resume | `FIELD.md`, manifest, active task, evidence/decision records, last handoff | Reconstruct the current state and show it to the user | Resume summary; no new decision inferred | If state is missing or inconsistent, report the gap and stop before changing the record |
| Orient | Resume summary and current request | Identify stage/gate, owners, evidence, blockers, and current decision | One proposed next task | Ask essential questions together and wait if answers are required |
| Route | Request, state, contract IDs | Select the smallest relevant F.I.E.L.D. task; stages may be skipped with rationale | Task brief with expected artifact and checks | Do not force a waterfall or open multiple active tasks by default |
| Execute | Task brief, supplied evidence, authorized files | Work within the stated scope and authority | Draft artifact or code changes with traceable claims | Label facts, inference, assumption, proposal, and unresolved items |
| Verify | Changed artifact, source references, explicit criteria | Check completeness and evidence limits; optional independent evaluation only when justified | Findings and any suggested revisions | Missing or contradictory evidence is a gap, never an automatic pass |
| Persist and hand off | Current state, changes, findings, blockers | Save state outside chat and prepare one bounded next action | Updated records and session handoff | Interrupted work remains in progress or blocked |
| Human decision | Named decision and accountable owner | Present evidence, uncertainty, and decision request | Owner-confirmed decision, if supplied | Wait; the harness cannot create approval or mark work approved on the owner's behalf |

## State model

Session progress is separate from artifact status. The following machine values are **proposed** and must not replace the artifact statuses in `contracts/artifacts.json`.

| Session state | Meaning |
|---|---|
| `not_started` | No bounded task has begun |
| `in_progress` | A task is underway and has not met its verification criteria |
| `blocked` | Work cannot continue because an input, dependency, or condition is missing |
| `waiting_for_human` | A named human decision, confirmation, or approval is required |
| `handed_off` | A session ended with a durable handoff and a next action |
| `done` | The bounded task met its stated checks; this does not mean the engagement or a human approval is complete |

A session record should identify the engagement and runtime, active stage/gate, bounded task, expected artifact IDs, task owner or decision owner when known, verification criteria, state, changed files, evidence references, decisions, blockers, and one next action. Unknown owners remain explicitly unresolved. The canonical file format and schema are implementation decisions to be recorded before #9 is built.

## Handoff contract

Every session handoff records:

- active stage/gate and bounded task;
- work completed and artifacts changed;
- evidence and source references, with limits;
- decisions made and their source/authority;
- blockers or unresolved questions;
- one next action, its expected output, and the decision owner when relevant.

A handoff describes progress; it does not approve the work. Resume reads the record, reports its status, and continues only within the recorded authority.

## Commands and rollout

The dependency-free starter script `python3 starter/field.py` currently provides `init`, `status`, `resume`, and `handoff`. The packaged `field` command and `validate` operation remain planned for issue #11 and issue #5.

The current session record is `.field/session.json` with proposed schema version `0.1`; `.field/session-handoff.md` appends human-readable handoff entries. The CLI initializes without overwriting, reports status, summarizes the latest state, and records a handoff. These local operations do not call a model API or approve work. The schema may change before review.

Keep runtime adapters and command operations provider-independent. Add update/remove and optional planner/evaluator support only after the core lifecycle and file ownership are defined.

## Related contracts and implementation issues

- [Stages and gates](../../contracts/stages.json)
- [Artifact contract](../../contracts/artifacts.json)
- [Starter and agent selection](../../starter/README.md)
- [Issue #5 — deterministic validation](https://github.com/Modern-Ash/field/issues/5)
- [Issue #6 — engagement workspace generation](https://github.com/Modern-Ash/field/issues/6)
- [Issue #7 — coordinator behavior](https://github.com/Modern-Ash/field/issues/7)
- [Issue #9 — durable session lifecycle](https://github.com/Modern-Ash/field/issues/9)
- [Issue #11 — installer and native runtime integration](https://github.com/Modern-Ash/field/issues/11)
- [Spanish version](../es/harness.md)
