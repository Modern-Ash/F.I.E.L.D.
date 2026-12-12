# F.I.E.L.D. starter

Install the F.I.E.L.D. CLI on your computer, then initialize a workspace:

    uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git@v0.2.0"
    field init <workspace-path>

To initialize the current directory, run `field init .`. The wizard asks for language and agent runtime, then writes the selected runtime's project instructions and native skill/agent files into the workspace together with the F.I.E.L.D. stages, contracts, records, and localized artifact and ceremony templates. Only the selected runtime's integration files are generated.

Contributors can run `python3 starter/field.py init` from a source checkout. The checkout symlink installer is for local development; see the [installation guide](../docs/en/installation.md) for the product installation.

The wizard asks for language (English default, Spanish available), agent runtime, engagement name, and destination. The runtime choices show the generated integration type, native capability assessment, and smoke-test status. It creates one runtime-specific instruction entrypoint, the runtime's documented native skill/agent files, FIELD.md, .field/ records, an initial session state using schema 0.1, a manifest, a localized coordinator and evaluator protocol, the contracts under .field/contracts/, and all artifact and ceremony templates under .field/templates/. It checks all output paths before writing and rolls back files created by a failed write.

Instruction-file and native targets are listed in the [agent registry](agents.json). Native capability is `documented` where the format was checked against official vendor documentation (`unassessed` for Cursor); compatibility remains `manual_smoke_required` until a manual smoke result is recorded and reviewed by a human, then becomes `smoke_reviewed` (Claude Code, Codex, OpenCode, and GitHub Copilot as of 2026-12-10).

## Where artifacts go

`field init` copies blank templates to `.field/templates/` and creates `.field/artifacts/README.md`. It does not create completed artifacts. When the agent works on an artifact, it runs `field artifact <artifact-id>`, which copies the matching section from the stage template to `.field/artifacts/<artifact-id>.md` (for example, `.field/artifacts/mission-brief.md`). It updates that file as the engagement evolves.

When a session starts, the runtime skill points the agent to `.field/coordinator.md`. The agent runs `field resume .`, which prints session context and an inventory of artifact paths. It then opens only the relevant artifacts, source template, contract, and evidence/decision records for the requested task. The CLI does not load every artifact into the model context automatically.

See the [artifact flow guide](../docs/en/artifact-flow.md) for the full read/write and handoff cycle.

## Manual runtime smoke procedure

1. Initialize a synthetic engagement in the selected language and runtime.
2. Confirm the workspace contains the selected runtime-specific instruction entrypoint, localized templates, session record, manifest, and no conflicting or overwritten files.
3. Open the workspace with that runtime and ask the agent to read .field/coordinator.md, FIELD.md, and .field/session.json, then summarize their instructions and recorded state without editing them. Confirm it reports the recorded stage and status and does not invent owners or approvals.
4. Start a fresh agent session and ask it to resume. Confirm it reads the durable project records and identifies the latest handoff.
5. Record the runtime and version tested. Claim compatibility only for the tested runtime and observed behaviors. Complete one [smoke-test record](../docs/en/runtime-smoke-record.md); leave unsupported or unobserved checks Not run.

Local session commands, from a source checkout (with the installed CLI, use `field` instead; see the [CLI reference](../docs/en/cli-reference.md)):

    python3 starter/field.py status PATH
    python3 starter/field.py resume PATH
    python3 starter/field.py handoff PATH --task "Map the current workflow" --stage I --gate G1 --status handed_off --next-action "Review the map with the workflow owner"

Handoffs append to .field/session-handoff.md and update .field/session.json. The workspace also includes every contract artifact template and a ceremony record in the selected language. Repeat --artifact, --check, --completed, --changed-file, --evidence, --decision, and --blocker for additional entries. These commands operate on local files only; they do not call model APIs or approve work.

Choose the agent runtime here. Configure its model and provider in that runtime. F.I.E.L.D. never asks for or stores API keys.

Template catalogs: [English](../templates/en/index.md) · [Español](../templates/es/index.md).

Canonical coordinator: [English](../agent/coordinator.en.md) · [Español](../agent/coordinator.es.md).

See [Spanish guide](README.es.md) and [agent registry](agents.json).




## Install the command

For the checkout-based `field init` command, see the [installation guide](../docs/en/installation.md).

Validation: [Repository validation](../docs/en/validation.md).


Evaluator instructions: [English](../agent/evaluator.en.md) · [Guide](../docs/en/evaluation.md).


The session schema 0.1 is implemented by the local CLI but is an initial format, not a stable compatibility promise. Resume reads FIELD.md, the manifest, session state, decisions, evidence, and the latest handoff before surfacing the recorded next action. Run the synthetic init → handoff → resume walkthrough with [session-demo.sh](../scripts/session-demo.sh). A `done` handoff must list completed work and does not approve the engagement.
