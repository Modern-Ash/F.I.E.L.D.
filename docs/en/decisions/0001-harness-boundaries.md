# ADR 0001: F.I.E.L.D. harness boundaries and durable state

<!-- language-link -->
[Español](../../es/decisions/0001-harness-boundaries.md)


- **Status:** Proposed
- **Date:** 2026-12-09
- **Decision owners:** Unresolved
- **Related:** [Harness architecture](../harness.md), issues [#9](https://github.com/Modern-Ash/F.I.E.L.D./issues/9), [#10](https://github.com/Modern-Ash/F.I.E.L.D./issues/10), [#11](https://github.com/Modern-Ash/F.I.E.L.D./issues/11)

## Context

F.I.E.L.D. must work through a user-selected agent runtime and continue across fresh sessions. The starter now includes a local session CLI and a checkout-based installer; native runtime integrations still need manual smoke checks.

The design must avoid coupling F.I.E.L.D. to a model provider, chat history, or implied human approvals. It should support an incremental CLI and thin runtime integrations.

## Decision

1. Treat engagement files under `.field/` plus the root `FIELD.md` as the durable project source of truth. Chat history is not required for resume.
2. Keep F.I.E.L.D. method content and contracts provider-independent. A runtime entrypoint only points the selected agent to the canonical instructions and project records.
3. Let local F.I.E.L.D. scripts own file-oriented lifecycle operations. The CLI implements init, status, doctor, resume, handoff, evaluate, and validate; the checkout installer registers a `field` symlink.
4. Keep model and provider configuration inside the selected runtime. F.I.E.L.D. makes no model API calls by default and stores no provider credentials.
5. Allow one active bounded task by default. Optional planner/evaluator roles require a recorded reason such as task risk, complexity, or demonstrated quality benefit.
6. Keep machine session state distinct from artifact review/approval statuses. Only a named human owner can confirm an approval or operational acceptance.
7. Preserve user files: inspect target paths before writing and report conflicts rather than silently overwriting user content.

## Alternatives considered

- **Rely on chat history:** rejected because a fresh session must resume from project state.
- **Implement a F.I.E.L.D.-owned model runtime:** rejected because runtime/provider choice belongs to the user and would expand F.I.E.L.D. beyond its workflow harness.
- **Make multi-agent planning/evaluation mandatory:** rejected because it adds coordination and cost without a demonstrated need for every bounded task.
- **Store lifecycle only in one session handoff file:** not selected as the full model because decisions, evidence, and engagement metadata need stable locations; a handoff remains the compact continuation summary.

## Consequences

- The session record uses `.field/session.json` schema `0.1`; this is implemented but not yet a reviewed compatibility contract.
- The checkout installer writes a symlink under `~/.local/bin` by default and leaves the checkout and generated workspaces intact on uninstall.
- Runtime entrypoints are generated as instruction files or project rules, plus native skill/agent files where the vendor documents them; their behavior must be smoke-tested before compatibility is claimed.
- Validation and evaluation remain separate: deterministic checks find structural gaps; optional evaluation provides evidence-linked suggestions; humans decide.
- The CLI uses local files and Python standard-library operations; it does not call model APIs or store credentials.

## Open questions

- Which native runtime formats should receive first-party skill/agent packaging, and how will each be smoke-tested?
- Which person or project role will review and approve the proposed stage and artifact contracts?
- What compatibility/versioning policy should follow the initial session schema `0.1`?

No answer above is an approval or compatibility claim. Resolve these questions in implementation issues and update this ADR when reviewed.
