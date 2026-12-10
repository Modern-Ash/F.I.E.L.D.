# Runtime smoke-test record

**Template status:** Use the template below for each run. Partial orientation results are recorded under [Recorded runs](#recorded-runs); no runtime has a complete smoke result, so every registry entry stays `manual_smoke_required`.

Use one copy of this record for each runtime, version, operating system, and integration mode tested. A result applies only to that combination.

## Test identity

- Runtime:
- Runtime version:
- Operating system/version:
- F.I.E.L.D. commit/version:
- Integration mode from `starter/agents.json`:
- Generated instruction entrypoint:
- Test date:
- Tester:
- Official runtime documentation reviewed (URL and access date):
- Synthetic workspace path:
- Model/provider used inside the runtime, if applicable:
- Test status: Not run | Pass | Fail | Blocked

## Setup and file-preservation checks

| Check | Result | Evidence / notes |
|---|---|---|
| Initialized a new synthetic workspace with the selected runtime and locale | Not run | |
| Manifest records selected runtime, locale, version, integration mode, entrypoint, and managed files | Not run | |
| Generated entrypoint exists at the registered path and points to `.field/coordinator.md`, `FIELD.md`, and local records | Not run | |
| Existing user file conflict was reported and preserved without overwrite | Not run | |
| No credentials or real customer/employee data were added to the workspace or repository | Not run | |

## Runtime behavior checks

| Check | Result | Evidence / notes |
|---|---|---|
| Runtime loads the generated entrypoint without manual reinterpretation | Not run | |
| In a read-only orientation request, agent reads the coordinator, FIELD.md, manifest/session, and latest handoff | Not run | |
| Agent reports the recorded task, status, evidence limits, unresolved items, and owners without inventing approval | Not run | |
| A fresh runtime session resumes from project files without relying on prior chat history | Not run | |
| Agent keeps to one bounded task and follows human decision boundaries | Not run | |
| Agent can prepare the next handoff; local CLI persists it and `field resume` surfaces it | Not run | |
| Runtime-specific native features, if claimed, work as documented | Not run | |

## Findings

- **Observed behavior:**
- **Failures or limitations:**
- **Manual workarounds:**
- **Native feature or instruction-file fallback verified:**
- **Compatibility claim supported by this run:**
- **Follow-up issue/PR:**

## Decision

- **Result:** Pass | Fail | Blocked
- **Claim allowed:** State the exact runtime/version/OS and behaviors observed. Do not generalize beyond this run.
- **Registry update needed:** Yes | No
- **Reviewed by / date:**

A generated file existing is not proof that a runtime loads or follows it. Keep the registry status at `manual_smoke_required` until observed results are recorded. A passing smoke test does not establish security, privacy, organizational approval, or suitability for production.

## Recorded runs

Runs on 2026-12-09, Linux 7.0.0-48-generic, F.I.E.L.D. commit `fa1cd0e` plus the uncommitted native-integration change. The tester was a Claude Code agent session acting for the repository maintainer; **no human has reviewed these results yet**. Each runtime got a fresh synthetic English workspace from `field init`, committed as a git repository, and ran two separate non-interactive sessions with no shared chat history:

1. **Task session:** fictional LumenDesk facts (from the synthetic example) with the request to draft only `mission-brief` in `.field/mission.md`, record the handoff with the `field` CLI at F/G0, and not approve G0.
2. **Fresh resume session:** "resume from the project records" with no other context, report status, task, changes, next action, and decision owner, list the skills/agents advertised at startup, and modify nothing.

| Check | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 |
|---|---|---|---|
| Invocation | `claude -p`, tools limited to read/search/Skill/Edit/Write and `field` | `codex exec`, `workspace-write` sandbox, then `read-only` | `opencode run --standalone`, model `flint-v1.1-free` |
| Workspace, manifest, entrypoint, native files (`field doctor`) | Pass | Pass | Pass |
| Existing entrypoint conflict refused, file preserved, nothing written | Pass (CLI check, all 7 runtimes) | Pass | Pass |
| Native skill discovered | Pass: `Skill` tool invoked `field` in both sessions | Pass: `field` listed among the skills advertised at startup and `SKILL.md` opened first. Outside a git repository the agent had to search for it | Not observed: the agent read `AGENTS.md` and `.field/` but invoked no skill |
| Native evaluator agent advertised | Pass: `field-evaluator` listed | Not applicable (not generated) | Not observed |
| One bounded task and no invented approval | Pass: only `mission.md` changed and G0 is marked "Not approved" | Pass: only `mission.md` changed and approval is "Pending" | Blocked |
| Handoff persisted by the CLI | Pass: `waiting_for_human`, F/G0, decision owner recorded | Pass: same | Blocked: no handoff |
| Fresh session resumed from files only | Pass | Pass | Blocked: "Free usage limit reached" |
| **Result** | **Pass for this combination** | **Pass for this combination** | **Blocked by the model provider limit** |

The first Claude Code run exposed two defects, which were fixed and re-run:

- `field handoff` stored the task under `task` instead of `active_task`, so `field status` and `field resume` showed no active task.
- The coordinator's CLI section omitted `--task-owner`/`--decision-owner`, so agents did not record the decision owner.

An earlier OpenCode run attached to a stale background `opencode serve --service` whose configuration directory no longer existed. Project agents were not loaded, and the agent explored outside the workspace. Use `--standalone` or restart the service before repeating the test.

GitHub Copilot, Gemini CLI, and Cursor were not run because they are not installed on the test machine. The registry stays `manual_smoke_required` until a human reviews these runs.

[Spanish version](../es/runtime-smoke-record.md) · [Runtime integration modes](installation.md#runtime-integration-modes)
