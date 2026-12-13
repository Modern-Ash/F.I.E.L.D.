# F.I.E.L.D. harness architecture

**Status: the installable CLI and workspace scaffold are released and tested in CI. The maintainer reviewed smoke results for Claude Code, Codex, OpenCode, and GitHub Copilot; the other runtimes still need a manual smoke check** (see the [smoke-test record](runtime-smoke-record.md)). Stage and artifact contracts remain proposals until explicitly reviewed.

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

The workspace under `.field/` is the durable source of engagement state. The agent conversation is temporary working context. A runtime entrypoint points the agent to F.I.E.L.D. instructions and workspace records; it should remain thin and should not fork the method.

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

Session progress is separate from artifact status. The local CLI currently reads and writes `.field/session.json` with schema version `0.1`. This implemented schema is an initial format, not a reviewed or stable compatibility promise.

| Session state | Meaning |
|---|---|
| `not_started` | No bounded task has begun |
| `in_progress` | A task is underway and has not met its verification criteria |
| `blocked` | Work cannot continue because an input, dependency, or condition is missing |
| `waiting_for_human` | A named human decision, confirmation, or approval is required |
| `handed_off` | A session ended with a durable handoff and a next action |
| `done` | The bounded task met its stated checks; this does not mean the engagement or a human approval is complete |

Gate decisions are stored in `gate_decisions` in the session record and appended to `.field/decisions.md`. This field is optional, so workspaces created by v0.1.0 remain readable. A gate advances the session but does not enforce the sequence: `field handoff` only warns when the stage moves past a gate without a recorded `go`. The CLI records who decided; it cannot verify their identity or authority.

The session record carries engagement/runtime and locale, active stage/gate and task, owners when known, verification criteria, status, evidence and decisions, blockers, changed files, next action, and handoff history. Unknown owners remain explicitly unresolved.

## Handoff contract

Every session handoff records:

- active stage/gate and bounded task;
- work completed and artifacts changed;
- evidence and source references, with limits;
- decisions made and their source/authority;
- blockers or unresolved questions;
- one next action, its expected output, and the decision owner when relevant.

A handoff describes progress; it does not approve the work. Resume reads the record, reports its status, and continues only within the recorded authority. A `done` handoff must list completed work.

## Commands and rollout

Install the CLI on your computer with `uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@v0.2.0"`, then run `field init <workspace-path>`. `./scripts/install.sh` is for contributors: it registers a symlink to the checkout and does not overwrite an existing command, and `./scripts/uninstall.sh` removes only that symlink. See the [installation guide](installation.md) for the full lifecycle and the runtime registry.

The local CLI provides these commands; the [CLI reference](cli-reference.md) has their options, files, and exit codes:

| Command | Purpose |
|---|---|
| `field init` | Select locale/runtime and create a workspace without overwriting user files |
| `field upgrade PATH` | Renew engine-owned files; never touch engagement records |
| `field status PATH` | Show durable session state |
| `field doctor PATH` | Check manifest, selected entrypoint, and managed files |
| `field resume PATH` | Read project context, decisions, evidence, and latest handoff; make no state change |
| `field handoff PATH ...` | Append a handoff and update session state |
| `field artifact ID PATH` | Create one working artifact from its template section, without overwriting |
| `field check PATH` | List missing or unfilled artifacts for a stage; structure only |
| `field confirm ID PATH --by NAME` | Record that a named person confirmed an artifact, or received the latest handoff with `handoff` as the ID |
| `field skip ID PATH --by NAME --reason TEXT` | Record that a named person agreed not to write an artifact |
| `field gate GATE PATH ...` | Record a go, revise, or stop decision made by a named person, with the gaps open at that moment |
| `field evaluate PACKET.json --workspace PATH` | Record evidence-linked evaluation findings without approving work |
| `field validate` | Check repository contracts, bilingual documents, links, and runtime registry |

Run `scripts/session-demo.sh` for a synthetic initialize → handoff → resume walkthrough. Run `field validate` for deterministic repository checks. These commands use local files; they do not call model APIs or decide approvals.

The runtime registry generates an instruction-file or project-rule entrypoint plus, where the vendor documents it, a native `field` skill and a `field-evaluator` agent. Native formats were checked against official documentation (see the [installation guide](installation.md#runtime-integration-modes)); Cursor stays instruction-only until its documentation is verified. Every native file points to the same `.field/` method and records. Generated files are not compatibility certification: a runtime moves from `manual_smoke_required` to `smoke_reviewed` only after a human reviews a recorded smoke run, and the claim covers only the versions in that record.

## Failure, pause, stop, and rollback boundaries

- **Pause** when essential context, evidence, access, or a required human decision is missing. Record the blocker and the condition needed to resume.
- **Stop** when an accountable owner rejects the work, a required safeguard cannot be met, or the authorized scope no longer applies. Preserve the record and do not present incomplete work as successful.
- **Revise** when evidence identifies a fixable gap; capture the finding, affected artifact, and verification needed for another review.
- **Rollback** is a human-owned operational decision. If a workflow change has been introduced, the accountable workflow/technical owner decides whether to restore the prior approved process and verifies the result. F.I.E.L.D. records the decision and evidence; the local CLI does not deploy, revert, or overwrite project files automatically.
- Preserve prior records and identify changed files so an owner can choose a safe recovery path. Do not delete user work to simulate rollback.

These are harness boundaries, not an automated rollback capability or organizational policy. Confirm the accountable owner and recovery procedure for each engagement before relying on them.

## Related contracts and implementation issues

- [Stages and gates](../../contracts/stages.json)
- [Artifact contract](../../contracts/artifacts.json)
- [Starter and agent selection](../../starter/README.md)
- [Installation guide](installation.md)
- [Evidence-based evaluation](evaluation.md)
- [Repository validation](validation.md)
- [Coordinator protocol](../../agent/coordinator.en.md)
- [Issue #5 — deterministic validation](https://github.com/Modern-Ash/F.I.E.L.D./issues/5)
- [Issue #6 — engagement workspace generation](https://github.com/Modern-Ash/F.I.E.L.D./issues/6)
- [Issue #7 — coordinator behavior](https://github.com/Modern-Ash/F.I.E.L.D./issues/7)
- [Issue #9 — durable session lifecycle](https://github.com/Modern-Ash/F.I.E.L.D./issues/9)
- [Issue #10 — harness architecture](https://github.com/Modern-Ash/F.I.E.L.D./issues/10)
- [Issue #11 — installer and native runtime integration](https://github.com/Modern-Ash/F.I.E.L.D./issues/11)
- [Spanish version](../es/harness.md)
