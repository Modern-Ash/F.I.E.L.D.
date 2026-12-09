# ADR 0001: FIELD harness boundaries and durable state

- **Status:** Proposed
- **Date:** 2026-12-09
- **Decision owners:** Unresolved
- **Related:** [Harness architecture](../harness.md), issues [#9](https://github.com/Modern-Ash/field/issues/9), [#10](https://github.com/Modern-Ash/field/issues/10), [#11](https://github.com/Modern-Ash/field/issues/11)

## Context

FIELD must work through a user-selected agent runtime and continue across fresh sessions. The current starter creates a few Markdown records and a runtime instruction file, but the repository does not yet define a common session schema or a complete install lifecycle.

The design must avoid coupling FIELD to a model provider, chat history, or implied human approvals. It should support an incremental CLI and thin native runtime integrations.

## Decision

1. Treat engagement files under `.field/` plus the root `FIELD.md` as the durable project source of truth. Chat history is not required for resume.
2. Keep FIELD method content and contracts provider-independent. A runtime adapter only points the selected agent to the canonical instructions and project records.
3. Let the local FIELD CLI/scripts own file-oriented lifecycle operations: initialize, inspect status, validate, resume, and write a session handoff. The planned command names are not a claim that these commands exist today.
4. Keep model and provider configuration inside the selected runtime. FIELD makes no model API calls by default and stores no provider credentials.
5. Allow one active bounded task by default. Optional planner/evaluator roles require a recorded reason such as task risk, complexity, or demonstrated quality benefit.
6. Keep machine session state distinct from artifact review/approval statuses. Only a named human owner can confirm an approval or operational acceptance.
7. Preserve user files: inspect all target paths before writing and report conflicts without partial or silent overwrites.

## Alternatives considered

- **Rely on chat history:** rejected because a fresh session must resume from project state.
- **Implement a FIELD-owned model runtime:** rejected because runtime/provider choice belongs to the user and would expand FIELD beyond its workflow harness.
- **Make multi-agent planning/evaluation mandatory:** rejected because it adds coordination and cost without a demonstrated need for every bounded task.
- **Store lifecycle only in one session handoff file:** not selected as the full model because decisions, evidence, and engagement metadata need stable locations; a handoff remains the compact continuation summary.

## Consequences

- The session file format and schema must be specified before implementing issue #9.
- The installer must own its file manifest and distinguish created files from pre-existing user files before offering update or removal.
- Native adapters can be added independently while pointing to the same FIELD method and state.
- Validation and evaluation remain separate: deterministic checks find structural gaps; optional evaluation provides evidence-linked suggestions; humans decide.
- The CLI should start with local operations and remain dependency-light where practical.

## Open questions

- What exact session record format and versioning policy should issue #9 use?
- Should `field init` be packaged as an installable Python command, a standalone script, or both?
- Which native runtime integrations will be smoke-verified for the first release?
- Which person or project role will review and approve the proposed contracts?
- What update/uninstall behavior is safe once users edit generated files?

No answer above is an approval or compatibility claim. Resolve these questions in implementation issues and update this ADR when reviewed.
