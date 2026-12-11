# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

A stage-based harness for taking an AI opportunity from a real operating problem to a tested, evidence-backed workflow with named human ownership.

F.I.E.L.D. provides a CLI, project instructions and runtime-specific agent files, durable engagement records, artifact templates, handoffs, and local validation. The selected agent works through the stages with the user; the CLI keeps project state on disk.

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

## Try F.I.E.L.D.

Install the CLI once on your computer with uv:

```sh
uv tool install "git+https://github.com/Modern-Ash/F.I.E.L.D..git"
field --help
```

Initialize the workspace you want to use:

```sh
field init <workspace-path>
```

The setup asks for the documentation language and agent runtime. It then writes the workflow, artifact templates, records, and only the instructions and native skills for the runtime you selected into that workspace. To initialize the current directory, run `field init .`.

Open the selected agent from the generated workspace. Its F.I.E.L.D. skill or instructions point it to the coordinator and .field records. Start with one bounded task and supplied context; the agent should ask about essential gaps, draft the relevant artifact, and prepare a handoff for review.

For setup, runtime-specific details, and a smoke-test procedure, see the [Starter guide](starter/README.md), [installation guide](docs/en/installation.md), and [runtime smoke-test record](docs/en/runtime-smoke-record.md).
## What the harness does

- Creates a localized engagement workspace with instructions, templates, contracts, manifest, and session records.
- Selects an agent-runtime integration and generates documented native skill/agent files where supported.
- Keeps session state, decisions, evidence, and handoffs in .field so a fresh session can resume.
- Provides local commands for init, status, doctor, resume, handoff, evaluate, and repository validate.

## What it does not do

- It does not select or configure the model/provider inside the chosen agent runtime. Configure that in the agent you selected.
- It does not call model APIs, store provider credentials, make organizational decisions, or approve artifacts.
- It does not automatically complete all five stages. The user and selected agent work through the requested task and review each handoff.
- A complete generated workspace or a passing smoke test does not establish permission to use data, production readiness, or organizational approval.

## Explore the project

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

## Current status

The local CLI and workspace scaffold are implemented. Stage and artifact contracts remain proposed. Runtime-specific native capability is documented only where its format has been checked; runtime compatibility remains manual_smoke_required until observed behavior has been reviewed for that runtime/version. See the [smoke-test record](docs/en/runtime-smoke-record.md).

F.I.E.L.D. is independent and is not affiliated with or endorsed by its design references.

## License

F.I.E.L.D. is released under the [MIT License](LICENSE). The OpenAI Academy AI Leadership course is a methodology source only: its text is not redistributed here (see [design references](docs/en/references.md)).

**English is canonical.** [Read the Spanish overview](README.es.md) or the full [English documentation](docs/en/README.md).
