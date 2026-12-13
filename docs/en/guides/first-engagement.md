# Your first engagement, step by step

<!-- language-link -->
[Español](../../es/guides/primer-engagement.md)

This guide takes you from an empty project to a recorded G0 decision, and explains how to continue through the other stages. You work in your own project, not in the F.I.E.L.D. repository. For what each stage means, see the [method](../method.md); for every option, see the [CLI reference](../cli-reference.md).

The names and outputs below are synthetic.

## Before you start

- Install the CLI: see the [installation guide](../installation.md).
- Install and configure the agent you will use. F.I.E.L.D. does not manage its model or credentials.
- Know who can decide on this engagement. If you do not know yet, say so: the gap is recorded as Unresolved.
- Check that you are allowed to share the information you give to the agent.

## 1. Create the workspace

From your project directory:

```sh
field init . --runtime claude-code --lang en --name "Service desk replies"
field doctor
```

`field doctor` must end with `Missing files: 0`. The other runtime IDs are in the [CLI reference](../cli-reference.md#field-init). Without options, `field init .` asks for the same information. Commit the new files to Git: F.I.E.L.D. keeps only the current version of each document, and Git keeps the history.

## 2. Frame the mission with your agent

Open the agent **in the workspace directory** and ask for `field-frame`, with what you already know:

> Use field-frame. Support analysts spend too long writing replies to routine access questions. Ana Example runs the service desk.

In Claude Code you can type `/field-frame`. In a runtime without native skills, ask the agent to follow `.field/commands/field-frame.md`.

Expect this sequence:

1. The agent asks up to five questions and stops. Answer them; "I don't know" is a valid answer.
2. It drafts one artifact, normally `mission-brief`, and shows what remains open.
3. You correct it or ask for the next one: `stakeholder-decision-map`, `opportunity-portfolio`, and `value-hypothesis`.

The documents are Markdown files in `.field/artifacts/`. You can edit them yourself.

## 3. Review and confirm

See what is missing at any time:

```console
$ field check
F — Frame the mission | G0 — Mission fit
- mission-brief: filled in; not confirmed
- stakeholder-decision-map: missing
- opportunity-portfolio: missing
- value-hypothesis: missing
No decision recorded for this gate.
Structure only: this does not assess content or approve anything.
```

When the accountable person has read an artifact and accepts it, tell the agent explicitly, for example: "Ana Example confirms the mission brief." The agent then records it. You can also do it yourself:

```sh
field confirm mission-brief --by "Ana Example" --note "Service desk manager"
```

If the file changes later, `field check` shows `changed since confirmed` and the new content needs a new confirmation. A confirmation is a record, not a digital signature: see [document lifecycle and confirmation](../artifact-flow.md#document-lifecycle-and-confirmation).

## 4. Decide the gate

Ask for `field-gate` (`/field-gate` in Claude Code). The agent compares the key rules with their sources, presents the evidence, its limits, and the gaps, then waits. The decision owner answers with a decision **and a reason**:

> Ana Example decides go for G0, because the scope is limited to routine replies and she reviews every message.

| Decision | Use it when | What happens |
|---|---|---|
| `go` | The evidence is enough to continue | The session moves to the next stage |
| `revise` | Something can be fixed in this stage | The session stays in this stage |
| `stop` | The work must not continue | The session is blocked until the owner decides otherwise |

"Let's continue" is not a decision, and the agent should not record it as one. Gaps do not prevent a `go`: they are recorded with it in `.field/decisions.md`.

## 5. Close the session and resume later

Before you close the agent, ask it to record a handoff. It stores what was done, what is blocked, and one next action.

In a new session, or when another person takes over:

```sh
field resume
```

The person taking over can record that they received it:

```sh
field confirm handoff --by "Luis Example"
```

Then open the agent and ask: "Resume the F.I.E.L.D. engagement and tell me the next action."

## 6. Continue through the other stages

Each stage has its own guided procedure. Ask for **one artifact at a time**. `field-gate` works for every gate.

| Stage | Example request | Gate |
|---|---|---|
| **I** Investigate | "Use field-investigate. Draft `operational-reality-map` from these interview notes." | G1 |
| **E** Engineer | "Use field-engineer. Draft `ai-human-boundary` from the confirmed reality map." | G2 |
| **L** Launch | "Use field-launch. Draft `evaluation-results` from these test results and compare them with the baseline." | G3 |
| **D** Deliver | "Use field-deliver. Draft `runbook` for the operating owner." | G4 |

For each stage, repeat the same cycle: draft, review, confirm, `field check`, `field-gate`, handoff. The [artifact flow](../artifact-flow.md#stage-by-stage-map) lists each stage's artifacts and the inputs they need, and the [operating playbook](end-to-end-playbook.md) describes the work itself.

You can go back to an earlier stage when evidence changes. Record it with a handoff that names both the stage and its gate:

```sh
field handoff --stage I --gate G1 --status in_progress \
  --task "Repeat the baseline" --next-action "Collect 20 more tickets"
```

## 7. Optional: ask for an independent review

Before an important gate, ask for the `field-evaluator` agent, or ask a separate session to follow `.field/evaluator.md`. It records a recommendation in `.field/evaluations/`; it never approves. See [evidence-based evaluation](../evaluation.md).

## Common questions

**Do I have to produce every artifact?** No. Leave out what does not apply and record who agreed and why: `field skip ID --by "Ana Example" --reason "..."`. Without that record, `field check` lists it as missing and the gate records it as a gap.

**Is there a shorter route?** Yes, proposed for low-risk work that one person does and decides, with no sensitive data. Ask the agent for the light route: the same stages and gates, with one artifact per stage. It records the others with `field skip` after you agree.

**What if I change a document after a `go`?** The person who decided says whether the decision still applies or the gate must be repeated. If it still applies, record `go` again with the reason; the session stays where it is.

**Can several people work on the same workspace?** Yes, one at a time, through Git and handoffs. F.I.E.L.D. does not lock files or merge simultaneous sessions.

**Can I use two agents in one workspace?** `field init` installs the files for one runtime only. Another agent can still read `.field/coordinator.md` if you ask it to.

**How do I get a new F.I.E.L.D. version?** Update the CLI, then run `field upgrade` in the workspace. See [upgrade a workspace](../installation.md#upgrade-a-workspace).

[Guide index](index.md) · [Synthetic example of all five stages](../../../examples/synthetic-engagement/README.md)
