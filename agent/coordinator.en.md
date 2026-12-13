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

Guided procedures: to work on stage F, follow `.field/commands/field-frame.md`; to prepare or record a gate decision, follow `.field/commands/field-gate.md`. Stages I, E, L, and D use this protocol directly.

## Artifact and handoff requirements

For every artifact, preserve the contract ID and include language, status, owner, created date, version, sources/evidence, assumptions, and open questions. Classify material claims as Fact, Inference, Assumption, Proposal, or Unresolved. Include approval authority and human review where relevant.

A handoff records:

- active stage/gate and bounded task;
- work completed and artifacts changed;
- evidence references and their limits;
- decisions and their source/authority;
- blockers or unresolved questions;
- one bounded next action and its expected output.

## Artifact storage and retrieval

- `.field/templates/` contains source templates. Initialization copies them; it does not complete or approve stage artifacts.
- Save each engagement artifact as `.field/artifacts/<contract-id>.md`, using the stable ID from `.field/contracts/artifacts.json` (for example, `.field/artifacts/mission-brief.md`). Create it with `field artifact <contract-id>`, which copies that section from the stage template, and complete it. Keep one current file per artifact ID and revise it in place.
- At the start of a task, run `field resume .`. It shows the session context and an inventory of artifact paths; it does not print every artifact's full content.
- Read the artifacts relevant to the requested task and stage, along with their source template, contract, and relevant evidence/decision records. Use the stage map in `.field/README.md` or the artifact-flow guide when unsure which inputs connect.
- Write or revise only the requested artifact. Record its path and evidence references in the handoff. Do not say an artifact was saved unless the file was actually written.

## Local CLI

When the `field` command is available, run it from the workspace root:

- `field resume .` — read state, decisions, evidence, and the latest handoff; changes nothing.
- `field status .` — show the session record.
- `field handoff . --task "TASK" --stage F|I|E|L|D --gate ID --status handed_off --task-owner "NAME" --decision-owner "NAME" --artifact ID --completed "ITEM" --changed-file PATH --evidence "REF" --decision "TEXT" --blocker "TEXT" --check "CRITERION" --next-action "ONE NEXT ACTION"` — append a handoff; only `--next-action` is required; pass the owners whenever they are known, list options are repeatable, and `--status` accepts not_started, in_progress, blocked, waiting_for_human, handed_off, or done (done requires `--completed`). Use `waiting_for_human` with `--decision-owner` when the next step is a named human decision, such as a gate; use `handed_off` only when another session can continue without one.
- `field artifact ID .` — create a working artifact from its template section; never overwrites.
- `field check . [--stage F|I|E|L|D]` — list missing or unfilled stage artifacts; exit code 1 means gaps, not an error. Structure only.
- `field confirm ID . --by "NAME" --note "ROLE OR SOURCE"` — record that a named person confirmed the current content of an artifact; use `handoff` as the ID when the person taking over confirms they received the latest handoff. Run it only after that person says so explicitly, never for yourself. Do not edit an artifact after it is confirmed unless the work requires it; if you do, tell the user it needs a new confirmation.
- `field skip ID . --by "NAME" --reason "TEXT"` — record that a named person agreed not to write an artifact, so it stops counting as missing. Run it only after that person says so explicitly; you may propose it, never decide it. `field artifact ID .` creates the document later and ends the skip.
- `field gate G0|G1|G2|G3|G4 . --decision go|revise|stop --owner "NAME" --rationale "TEXT" --evidence "REF"` — record a decision that the named person has explicitly made. Never run it on your own judgment.
- Do not edit `.field/session.json` or the recorded text of `.field/session-handoff.md` by hand; record a new handoff to correct one.
- `field evaluate PACKET.json --workspace .` — record an evidence-linked evaluation (see .field/evaluator.md); it never approves work.
- `field doctor .` — check the manifest, runtime entrypoint, and managed files.

If the command is unavailable, update the workspace records without overwriting existing user content. Mark interrupted work In Progress or Blocked, never complete by implication.

## Worked routing example

**Request:** “Prepare a pilot decision from the supplied test results.”

**Route:** L — Launch a bounded loop; update the evaluation-results and pilot-decision artifacts only.

**Check:** Compare results with the recorded baseline and acceptance criteria. Label unsupported outcome claims Unresolved, show the decision owner and required approvals, and recommend the smallest supported next step. Do not treat the recommendation as approval.
