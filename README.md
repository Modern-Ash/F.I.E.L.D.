# F.I.E.L.D.

[![Validate F.I.E.L.D.](https://github.com/Modern-Ash/F.I.E.L.D./actions/workflows/validate.yml/badge.svg)](https://github.com/Modern-Ash/F.I.E.L.D./actions/workflows/validate.yml) [![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)
<p align="center">
  <img src="https://raw.githubusercontent.com/Modern-Ash/F.I.E.L.D./main/assets/branding/field-logo.png" width="76" alt="F.I.E.L.D. logo: five connected workflow nodes" />
</p>

<p align="center">
  <img src="https://raw.githubusercontent.com/Modern-Ash/F.I.E.L.D./main/assets/branding/field-banner.jpg" alt="F.I.E.L.D. workflow across Frame, Investigate, Engineer, Launch, and Deliver, with a human decision gate before delivery" width="100%" />
</p>

**Forward-deployed Implementation, Engineering, Learning & Delivery**

A stage-based harness for taking an AI opportunity from a real operating problem to a tested, evidence-backed workflow with named human ownership.

F.I.E.L.D. provides a CLI, project instructions and runtime-specific agent files, durable engagement records, artifact templates, handoffs, and local validation. The selected agent works through the stages with the user; the CLI keeps project state on disk.

This repository is the **engine**. You install its CLI once and deploy it into your own project or workspace with `field init`; you and your agent work there, not in this repository.

## Documentation atlas

Explore stages, artifacts, handoffs, gates and guides in the [bilingual HTML portal](docs/index.html). Download the file and open it in a browser, or publish it through GitHub Pages. GitHub displays HTML source in its file viewer. See the [portal setup guide](docs/site/README.md).

## The five stages

| Stage | Name | Main outcome | Gate |
|---|---|---|---|
| **1 of 5 · F** | Frame the mission | Choose a priority, outcome, owner, and evidence question | **G0 · Mission fit** |
| **2 of 5 · I** | Investigate the work | Map the real workflow, baseline, evidence, and constraints | **G1 · Reality sufficiency** |
| **3 of 5 · E** | Engineer the intervention | Define AI/human boundaries, safeguards, requirements, and tests | **G2 · Build-ready** |
| **4 of 5 · L** | Launch a bounded loop | Run an authorized test, support users, and assess evidence | **G3 · Pilot decision** |
| **5 of 5 · D** | Deliver, operate and learn | Transfer to an accepted operating owner and maintain the workflow | **G4 · Operational acceptance** |

```mermaid
flowchart LR
    F["1/5 · F — Frame"] --> I["2/5 · I — Investigate"]
    I --> E["3/5 · E — Engineer"]
    E --> L["4/5 · L — Launch"]
    L --> D["5/5 · D — Deliver"]
```

This is the default route, not a mandatory waterfall. The work can loop back when evidence changes. A gate is a human decision point, not automatic approval. See the [stage-by-stage method](docs/en/method.md) and [detailed operating playbook](docs/en/guides/end-to-end-playbook.md).

## Quickstart

You need [uv](https://docs.astral.sh/uv/) and Python 3.10 or newer. Install the published CLI from PyPI, then create a workspace:

```sh
uv tool install field-engagement-cli
field --version
field init my-engagement
cd my-engagement
field doctor
```

`field init` asks three questions: documentation language, agent runtime, and engagement name. To use the current directory, run `field init .`. For unreleased changes from the public GitHub repository, install its default branch with `uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"`. The [releases page](https://github.com/Modern-Ash/F.I.E.L.D./releases) also provides wheels and source distributions.

Then open your selected agent in the workspace and ask for `field-frame` with what you know about the problem (in Claude Code, `/field-frame`). The agent asks about essential gaps, drafts the mission brief, and records a handoff for your review. **Next: [your first engagement, step by step](docs/en/guides/first-engagement.md).**

## What `field init` creates

| Path | What it holds |
|---|---|
| `FIELD.md` | Engagement overview the agent and people read first |
| `.field/coordinator.md`, `.field/evaluator.md` | Protocols for the working agent and the independent evaluator |
| `.field/artifacts/` | Your working artifacts, named by contract ID, such as `.field/artifacts/mission-brief.md` |
| `.field/templates/` | Localized source templates; a template is not a completed artifact |
| `.field/session.json`, `.field/session-handoff.md` | Durable session state and readable handoff history |
| `.field/mission.md`, `.field/decisions.md`, `.field/evidence.md` | Engagement records |
| `.field/commands/` | Guided procedures: one for each stage, and `field-gate` |
| `.field/contracts/`, `.field/manifest.json` | Stage, artifact, and criteria contracts; language, runtime, version, and managed files |
| Runtime files, such as `CLAUDE.md` and `.claude/skills/field/SKILL.md` | Only the entrypoint and native skill/agent files for the runtime you chose |

Everything is a local file in the workspace; commit it to your own repository if you want history. `field init` never overwrites: if any target file exists it lists the conflicts and writes nothing. From v0.2.0, an existing `AGENTS.md`, `CLAUDE.md`, `GEMINI.md`, or `.github/copilot-instructions.md` is not a conflict: your content stays and F.I.E.L.D. adds its own marked block. See the [artifact flow](docs/en/artifact-flow.md) for how artifacts connect.

## Work through an engagement

Each session follows the same loop: the agent reads the coordinator and `.field/` records, works on one bounded task, writes or updates artifacts, and records a handoff. You review the result. At each gate (G0 to G4) a named human decides whether to continue, loop back, or stop; the agent then records `waiting_for_human` and does not approve its own work.

The main commands are below; the [CLI reference](docs/en/cli-reference.md) has every option, the files each command writes, and the exit codes.

| Command | Use it to |
|---|---|
| `field init [path]` | Create a workspace |
| `field upgrade [path]` | Bring new skills, procedures, and templates to an existing workspace |
| `field status [path]` | Show stage, gate, status, owners, and next action |
| `field resume [path]` | Start a new session: status, engagement context, and latest handoff |
| `field handoff [path] --next-action "..."` | Record what was done and what comes next (`--task`, `--stage`, `--status`, `--artifact`, `--evidence`, `--decision`, `--blocker`, and more; see `field handoff --help`) |
| `field artifact ID [path]` | Create one artifact from its template, such as `mission-brief` |
| `field check [path]` | List missing or unfilled artifacts for the active stage |
| `field confirm ID [path] --by "..."` | Record that a named person confirmed an artifact, or received the latest `handoff` |
| `field skip ID [path] --by "..." --reason "..."` | Record that a named person agreed not to write an artifact, so it is not listed as missing |
| `field gate G0 [path] --decision go --owner "..." --rationale "..."` | Record the decision a named person made: `go`, `revise`, or `stop` |
| `field evaluate packet.json` | Record an independent evaluation of an evidence packet; it never approves |
| `field doctor [path]` | Check version, runtime, and that managed files are present |
| `field validate` | Check this repository's contracts, docs, and metadata (contributors) |

Each stage has a guided procedure: ask your agent for `field-frame`, `field-investigate`, `field-engineer`, `field-launch`, or `field-deliver`, and for `field-gate` to review a gate with its owner (in Claude Code, `/field-frame` and so on). They were tested with four runtimes in round 4 of the [smoke-test record](docs/en/runtime-smoke-record.md), which is pending maintainer review. For small, low-risk work by one person, ask for the light route: one artifact per stage.

To resume later, in a new agent session or with a different person, run `field resume` and continue from the recorded next action. See the [stage-by-stage method](docs/en/method.md), the [governance and handoffs guide](docs/en/guides/governance.md), and the [evaluation guide](docs/en/evaluation.md).

## Runtime support

| Runtime | Native skill/agent | Smoke status |
|---|---|---|
| Claude Code, Codex, OpenCode, GitHub Copilot | Documented | `smoke_reviewed` for the versions in the record |
| Gemini CLI | Documented | `manual_smoke_required`: not run |
| Cursor | Not assessed (project rule only) | `manual_smoke_required`: out of scope |
| Generic / manual | Not applicable | `manual_smoke_required` |

`smoke_reviewed` means the maintainer reviewed recorded results for specific runtime versions; it is not a compatibility certification. See the [runtime smoke-test record](docs/en/runtime-smoke-record.md) and the [installation guide](docs/en/installation.md#runtime-integration-modes). F.I.E.L.D. does not select or configure the model inside the runtime.

## Update and uninstall

```sh
uv tool upgrade field-engagement-cli
uv tool uninstall field-engagement-cli
```

`uv tool upgrade field-engagement-cli` installs the latest PyPI release. If you installed from a GitHub tag, install again using the new tag. Neither command touches existing workspaces. After updating the CLI, run `field upgrade --dry-run` and then `field upgrade` inside a workspace to renew its engine files; artifacts, decisions, evidence, and session state are not touched. Each workspace records the version that created it in `.field/manifest.json`. See [versions, CI, and releases](docs/en/installation.md#versions).

## Troubleshooting

| Problem | What to do |
|---|---|
| Installing from a private fork or source repository fails with `Repository not found` | Confirm your GitHub account has access and Git is authenticated, for example with `gh auth login` and `gh auth setup-git`. The published PyPI package does not require GitHub access |
| `field: command not found` after install | Run `uv tool update-shell`, then open a new terminal |
| `field init` lists files and writes nothing | Those files already exist. Choose an empty directory or move the listed files |
| `field doctor` reports missing files | Run `field upgrade`: it recreates missing engine files. Restore engagement records, such as `.field/mission.md`, from version control |
| The agent does not mention F.I.E.L.D. | Start it from the workspace directory, check `field doctor`, and ask it to read `.field/coordinator.md` |
| `Unsupported session schema version` | The workspace uses another session format. Install the CLI version recorded in `.field/manifest.json` |

## What the harness does

- Creates a localized engagement workspace with instructions, templates, contracts, manifest, and session records.
- Selects an agent-runtime integration and generates documented native skill/agent files where supported.
- Keeps session state, decisions, evidence, and handoffs in .field so a fresh session can resume.
- Provides the local commands listed under [Work through an engagement](#work-through-an-engagement).

## What it does not do

- It does not select or configure the model/provider inside the chosen agent runtime. Configure that in the agent you selected.
- It does not call model APIs, store provider credentials, make organizational decisions, or approve artifacts.
- It does not automatically complete all five stages. The user and selected agent work through the requested task and review each handoff.
- A complete generated workspace or a passing smoke test does not establish permission to use data, production readiness, or organizational approval.

## Explore the project

- [Workflow board and Miro diagrams](docs/diagrams/README.md)

- [Your first engagement, step by step](docs/en/guides/first-engagement.md)
- [CLI reference](docs/en/cli-reference.md)
- [Method: stages and gates](docs/en/method.md)
- [Detailed operating playbook: inputs, steps, outputs, roles, and handoffs](docs/en/guides/end-to-end-playbook.md)
- [Artifact flow](docs/en/artifact-flow.md)
- [Artifact templates](templates/en/index.md)
- [Governance and handoffs](docs/en/guides/governance.md)
- [Adoption planning](docs/en/guides/adoption.md)
- [Workflow design and testing](docs/en/guides/workflow-delivery.md)
- [Harness architecture](docs/en/harness.md)
- [Design references](docs/en/references.md)
- [Synthetic end-to-end example](examples/synthetic-engagement/README.md)
- [Changelog](CHANGELOG.md) · [Contributing](CONTRIBUTING.md) · [Security policy](SECURITY.md)

## Current status

The CLI and workspace scaffold are implemented and tested in CI. Stage and artifact contracts remain proposed. Runtime status is listed under [Runtime support](#runtime-support). See the [changelog](CHANGELOG.md) for the current version.

F.I.E.L.D. is independent and is not affiliated with or endorsed by its design references.

## License

F.I.E.L.D. is released under the [MIT License](LICENSE). The OpenAI Academy AI Leadership course is a methodology source only: its text is not redistributed here (see [design references](docs/en/references.md)).

**English is canonical.** [Read the Spanish overview](README.es.md) or the full [English documentation](docs/en/README.md).
