# CLI reference

<!-- language-link -->
[Español](../es/referencia-cli.md)

Commands of the `field` CLI in v0.2.0. For a walkthrough, see [your first engagement](guides/first-engagement.md). `field COMMAND --help` prints the same options.

## Common rules

- The workspace argument is optional in every command that has one, and defaults to the current directory.
- Commands work on local files. They do not call model APIs or the network.
- The CLI records the names it is given. It cannot verify identity or authority.
- Messages use the workspace language; errors are bilingual.

| Exit code | Meaning |
|---|---|
| `0` | The command finished. It does not mean that the work is approved |
| `1` | The command ran and found something to fix: gaps in `check`, missing files in `doctor`, missing context in `resume`, or errors in `validate` |
| `2` | The command could not run: wrong options, not a workspace, or an invalid or conflicting file. The message goes to standard error |

## Summary

| Command | Writes to |
|---|---|
| [`init`](#field-init) | A new workspace |
| [`upgrade`](#field-upgrade) | Engine files, `.field/manifest.json`, `.field/backups/` |
| [`status`](#field-status) | Nothing |
| [`resume`](#field-resume) | Nothing |
| [`doctor`](#field-doctor) | Nothing |
| [`artifact`](#field-artifact) | `.field/artifacts/ID.md` |
| [`check`](#field-check) | Nothing |
| [`confirm`](#field-confirm) | `.field/session.json`, `.field/confirmations.md` |
| [`skip`](#field-skip) | `.field/session.json`, `.field/decisions.md` |
| [`gate`](#field-gate) | `.field/session.json`, `.field/session-handoff.md`, `.field/decisions.md` |
| [`handoff`](#field-handoff) | `.field/session.json`, `.field/session-handoff.md` |
| [`evaluate`](#field-evaluate) | `.field/evaluations/` |
| [`validate`](#field-validate) | Nothing |

`field --version` prints the installed version.

## Workspace

### `field init`

```text
field init [target] [--runtime ID] [--lang en|es] [--name NAME]
```

Creates a workspace. It asks for any option you leave out; with all three options it asks nothing, and without `target` it creates a directory named after the engagement.

| Option | Values |
|---|---|
| `--runtime` | `codex`, `claude-code`, `opencode`, `cursor`, `copilot`, `gemini-cli`, `generic` |
| `--lang` | `en`, `es` |
| `--name` | Engagement name |

It does not overwrite files. See [deploy into an existing project](installation.md#deploy-into-an-existing-project). In a directory that is already a workspace it stops and points to `field upgrade`.

### `field upgrade`

```text
field upgrade [workspace] [--dry-run]
```

Brings the engine files to the version of the installed CLI. `--dry-run` only lists the changes. It also recreates engine files that were deleted, even when the version is the same. It never touches engagement records. See [upgrade a workspace](installation.md#upgrade-a-workspace).

### `field doctor`

```text
field doctor [workspace]
```

Shows the workspace version, runtime, and language, and checks that the managed files exist. It does not check their content or whether the agent reads them.

## Session

### `field status`

```text
field status [workspace]
```

Shows the recorded stage, gate, status, task, owners, next action, and blockers.

### `field resume`

```text
field resume [workspace]
```

Shows the status plus the engagement context, the latest recorded decision and evidence, the latest handoff, and the artifact list with its confirmations. It warns about artifacts changed or deleted since the latest handoff, and about edits to the handoff log.

### `field handoff`

```text
field handoff [workspace] --next-action TEXT [options]
```

Records the end of a work session and updates the state.

| Option | Meaning | If you leave it out |
|---|---|---|
| `--next-action` | One next action | Required |
| `--task` | Bounded task | Keeps the active task; required if there is none |
| `--stage` | `F`, `I`, `E`, `L`, or `D` | Keeps the current stage |
| `--gate` | Gate identifier, such as `G1` | Keeps the current gate |
| `--status` | `not_started`, `in_progress`, `blocked`, `waiting_for_human`, `handed_off`, `done` | `handed_off` |
| `--task-owner`, `--decision-owner` | Responsible people | Keeps the recorded ones |
| `--artifact` | Artifact ID; stores a fingerprint of its file | None |
| `--completed`, `--changed-file`, `--evidence`, `--decision`, `--blocker`, `--check` | Entries of the record | None |

The options in the last two rows can be repeated.

- `--stage` does not change the gate. When you change stage, pass both.
- `done` needs at least one `--completed`.
- Use `waiting_for_human` with `--decision-owner` when a person must decide next.
- Passing a gate without a recorded `go` gives a warning; the handoff is still recorded.
- `--decision` adds text to the handoff only. To record a gate decision, use `field gate`.

The states are described in the [state model](harness.md#state-model).

## Artifacts and decisions

### `field artifact`

```text
field artifact ID [workspace]
```

Creates `.field/artifacts/ID.md` from its template and prints the path. It does not overwrite an existing artifact. The IDs are in the [template catalog](../../templates/en/index.md).

### `field check`

```text
field check [workspace] [--stage F|I|E|L|D]
```

Lists the artifacts of a stage, by default the active one, with one of these results:

| Result | Meaning |
|---|---|
| `missing` | The file does not exist |
| `skipped by NAME: REASON` | The file does not exist, and that person agreed not to write it. It is not a gap |
| `template fields not filled in` | A line of the template is still unchanged |
| `filled in; not confirmed` | No template lines remain, and nobody confirmed it |
| `filled in; confirmed by NAME` | That person confirmed the current content |
| `filled in; changed since confirmed by NAME` | The content changed after the confirmation |

It also shows the gate decision, if there is one. If an artifact changed after a `go`, the person who decided must say whether the decision still applies or the gate must be repeated. It checks structure only, so a filled-in artifact can still be wrong.

### `field confirm`

```text
field confirm ID|handoff [workspace] --by NAME [--note TEXT]
```

Records that a person confirmed the current content of an artifact. With `handoff` as the ID, it records that they received the latest handoff. It rejects an artifact that is missing or has unfilled template fields. `--note` can hold the role, the source, or a condition.

### `field skip`

```text
field skip ID [workspace] --by NAME --reason TEXT
```

Records that a person agreed not to write an artifact. `field check` then shows it as skipped, and the gate lists it separately from the gaps. It rejects an artifact whose file exists. Creating the file with `field artifact`, or confirming one written by hand, ends the skip.

### `field gate`

```text
field gate G0|G1|G2|G3|G4 [workspace] --decision go|revise|stop --owner NAME --rationale TEXT [--evidence REF]
```

Records a decision that a person already made. `--evidence` can be repeated.

| Decision | New state |
|---|---|
| `go` | Next stage and gate, `handed_off`. For G4: `done` |
| `revise` | The stage of that gate, `in_progress` |
| `stop` | The stage of that gate, `blocked` |

It records the missing, unfilled, and unconfirmed artifacts with the decision, the skipped ones, and a fingerprint of each existing one. Gaps do not block it. After `go`, the decision owner is empty until the next one is known. If the gate already had a `go` and the work moved past it, recording `go` again renews the decision and leaves the session where it is.

### `field evaluate`

```text
field evaluate PACKET.json [--workspace PATH] [--previous PATH]
```

Checks an evaluation packet and saves a record with a recommendation: `Continue`, `Revise`, `Pause`, or `Stop`. The exit code is `0` for any recommendation. The packet path is relative to the current directory; the artifact path inside the packet is relative to the workspace. See [evidence-based evaluation](evaluation.md).

## Repository

### `field validate`

```text
field validate [root]
```

For contributors. Checks a F.I.E.L.D. source checkout, not a workspace. With the installed CLI, pass the path of the checkout; from the checkout, run `python3 starter/field.py validate`. See [repository validation](validation.md).
