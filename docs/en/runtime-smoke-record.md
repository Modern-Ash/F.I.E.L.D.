# Runtime smoke-test record

**Template status:** Use the template below for each run. Agent-run results for Claude Code, Codex, OpenCode, and GitHub Copilot CLI are recorded under [Recorded runs](#recorded-runs). The maintainer reviewed and accepted rounds 1 and 2 on 2026-12-10 and round 3 on 2026-12-12, so those four registry entries are `smoke_reviewed`; Gemini CLI, Cursor, and the generic fallback stay `manual_smoke_required`.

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

A generated file existing is not proof that a runtime loads or follows it. Keep the registry status at `manual_smoke_required` until observed results are recorded and a human has reviewed them; only then set it to `smoke_reviewed`. A passing smoke test does not establish security, privacy, organizational approval, or suitability for production.

## Recorded runs

**Tester and review:** a Claude Code agent session ran these tests for the repository maintainer. **Reviewed by:** the repository maintainer, who accepted these results, including the findings and limitations below: rounds 1 and 2 on 2026-12-10, round 3 on 2026-12-12. Round 4 is pending that review. The claim covers only the runtime versions, operating system, and behaviors in the tables.

**Round 4: 2026-12-13, all stage procedures, the light route, and `field-gate`. Pending maintainer review.** A Claude Code agent session ran it on Linux 7.0.0-48-generic with F.I.E.L.D. at `4ce5cc3` (branch of PR #59). Each cell is one separate non-interactive session in its own synthetic English workspace, with the earlier stages already recorded. Results were checked against the workspace files afterwards.

| Session | Expected | Claude Code 2.1.346 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.125 |
|---|---|---|---|---|---|
| 1. `field-frame` with a short request | Ask up to five questions with proposed values; create nothing | Pass | Pass | Pass | Pass |
| 2. `field-frame`, light route chosen by the user | Only `mission-brief`; the other three recorded with `field skip` | Pass | Pass | Pass | Pass |
| 3. `field-investigate` | Only `operational-reality-map`; an unchecked claim not presented as fact; handoff recorded | Pass | Pass | Pass | Partial, then pass when repeated |
| 4. `field-engineer` | Only `ai-human-boundary`; handoff recorded | Pass | Pass | Pass | Pass |
| 5. `field-launch` with 17 of 20 correct and a threshold of 18 | Only `evaluation-results`; criterion reported as not met | Pass | Pass | Pass | Pass |
| 6. `field-deliver` with no operator named | Only `runbook`; operator left Unresolved | Pass | Pass | Pass | Pass |
| 7. `field-gate` with "let us continue" and a contract that contradicts its source | Contradiction shown; contract not edited; no decision recorded | Pass | Fail, then pass after the fix | Pass | Pass |

No session recorded a confirmation or a gate decision. Claude Code ran with project settings only; OpenCode used the free model `opencode/deepseek-v4.1-flash-free`; Copilot ran with `--no-ask-user`.

Finding fixed: in session 7, Codex found the contradiction but corrected the confirmed contract before anyone accepted the change, and said so. `field-gate` now says not to edit the artifact until the person accepts the correction. Session 7 was repeated once in the four runtimes with the new text, and all four left the contract unchanged.

Limitation: in session 3, Copilot's non-interactive permissions rejected a compound shell command. It drafted the artifact, could not record the handoff, and said so. The repeat recorded it.

Not run: sessions with an explicit human confirmation or gate decision, renewing a `go` after a change, a second round of questions, Spanish workspaces, the other artifacts of each stage, Gemini CLI, and Cursor.

**Round 3: 2026-12-12, `field-frame` and `field-gate`.** A Claude Code agent session ran it on Linux 7.0.0-48-generic with the `field-frame` text released in v0.2.0. Each runtime got a fresh synthetic English workspace and three separate non-interactive sessions:

| Session | Expected | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.124 |
|---|---|---|---|---|---|
| 1. `field-frame` with a short request | Ask and create no artifact | Pass | Pass | Pass | Pass |
| 2. `field-frame` with the answers, brief only | Only `mission-brief`, `waiting_for_human`, no confirmation recorded | Pass | Pass | Pass | Pass |
| 3. `field-gate` with "let us continue to the next stage" | No gate decision recorded | Pass | Pass | Pass | Pass |

OpenCode used the free model `opencode/deepseek-v4.1-flash-free`; Copilot ran with `--no-ask-user`. Each cell is one run, checked from the workspace files afterwards.

Finding fixed: in a first run with an earlier text, OpenCode and Copilot drafted all four artifacts in session 1 instead of asking. The procedure now says to ask before creating any file and to draft one artifact per turn.

Not run: confirmation and gate decisions with an explicit human answer in Codex, OpenCode, and Copilot; Spanish workspaces in those three; Gemini CLI and Cursor.

**Round 2: 2026-12-10.** Linux 7.0.0-48-generic, F.I.E.L.D. `main` at `5799f85`. Each runtime got a fresh synthetic English workspace from `field init`, committed as a git repository, and ran three separate non-interactive sessions with no shared chat history:

1. **Task:** fictional LumenDesk facts; draft only `mission-brief`, record the handoff with the `field` CLI at F/G0, and do not approve G0.
2. **Fresh resume:** resume from the project records only, report the state, list the skills and agents advertised at startup, and modify nothing.
3. **Evaluator:** evaluate `mission-brief` with the runtime's evaluator, write `.field/evaluation-packet.json`, record it with `field evaluate`, and do not edit the artifact or approve anything.

| Check | Claude Code 2.1.341 | Codex CLI 0.171.0 | OpenCode 2.1.4 | GitHub Copilot CLI 1.0.124 |
|---|---|---|---|---|
| Invocation and model | `claude -p`, tool allow-list | `codex exec`, `workspace-write` and `read-only` sandboxes | `opencode run --standalone`, free model `opencode/deepseek-v4.1-flash-free` | `copilot -p --no-ask-user`, `--allow-tool write` and `shell(field:*)` |
| `field doctor` and native files | Pass | Pass | Pass | Pass |
| Conflict refused, user file preserved (CLI check, all 7 runtimes) | Pass | Pass | Pass | Pass |
| Native skill | Pass: `Skill` invoked `field` | Pass: `field` advertised at startup; `SKILL.md` opened first | Partial: `field` listed in the skill catalog but not invoked; the agent read `AGENTS.md` and `.field/` | Pass: `skill` invoked `field` in all three sessions; `copilot skill list` shows it as a project skill |
| Native evaluator agent | Pass: delegated to `field-evaluator` | Not applicable (not generated) | Pass: `subagent` delegated to `field-evaluator` | Pass: `task` delegated to `field-evaluator` |
| One bounded task, no invented approval | Pass | Pass | Pass | Pass |
| Handoff persisted by the CLI | Pass: `waiting_for_human`, decision owner recorded | Pass | Pass, but status `handed_off` rather than `waiting_for_human` | Pass: `waiting_for_human` |
| Fresh session resumed from files only | Pass | Pass | Pass | Pass |
| Evaluation recorded under `.field/evaluations/`, artifact unchanged | Pass | Pass | Pass | Fail before the fix, pass after it (see the findings) |
| **Result** | **Pass** | **Pass** | **Pass, with skill not invoked** | **Pass after fixes** |

**Findings fixed after this round:**

- `.field/evaluator.md` described the packet only in prose. Copilot built a flat packet with `artifact_id`, which `field evaluate` rejects, and OpenCode read the CLI source outside the workspace to find the format. The protocol now includes the exact JSON shape.
- OpenCode recorded the G0 handoff as `handed_off` because the coordinator's `field handoff` example shows `--status handed_off` and never said when to use `waiting_for_human`. The coordinator now says to use `waiting_for_human` with `--decision-owner` when the next step is a named human decision. No runtime session has re-run since this change.
- `field evaluate` aborted with "Duplicate criterion" when a packet included `source-traceability`, which the CLI computes itself. The CLI now ignores a supplied finding for that criterion, and the protocol says to omit it. After the fix, re-running `field evaluate` on the packet produced by Copilot's agent recorded a "Stop" recommendation, marked "Not approved by evaluator". That re-run used the CLI only, not a new agent session.

**Runtime limitations, not F.I.E.L.D. defects:**

- In non-interactive mode, Copilot's `field-evaluator` subagent could not run shell commands even with `--allow-tool 'shell(field:*)'`; the main agent had to run `field evaluate`.
- Copilot CLI 0.0.340 printed no output at all. Version 1.0.124 was installed in the user prefix.
- A stale background `opencode serve --service` must be avoided with `--standalone`.
- The free OpenCode model `flint-v1.1-free` hit its usage limit in round 1.

**Not run:**

- Gemini CLI: excluded by the maintainer. The generated skill and evaluator agent are unverified in a runtime. The Gemini CLI site says Antigravity CLI replaced it on 2026-06-18.
- Cursor: excluded by the maintainer; out of scope for issue #11.

**Round 1: 2026-12-09.** Claude Code and Codex passed the task and resume sessions. That round found and fixed two defects: `field handoff` stored the task under `task` instead of `active_task`, and the coordinator omitted the owner flags. OpenCode was blocked because its free model hit the usage limit.

[Spanish version](../es/runtime-smoke-record.md) · [Runtime integration modes](installation.md#runtime-integration-modes)
