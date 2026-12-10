# Design references and attribution

<!-- language-link -->
[Español](../es/references.md)


F.I.E.L.D. is an independent project, not affiliated with or endorsed by the sources below. It adapts concepts and public examples; it does not claim their code, names, or methods.

## OpenAI Academy AI Leadership — methodology source

The F.I.E.L.D. workflow adapts concepts from the **OpenAI Academy AI Leadership** course material supplied by the project owner. The material informs the leadership and delivery practices in this repository; F.I.E.L.D.'s F–I–E–L–D stages are its own forward-deployed workflow, not the course's official module names or sequence. The source excerpts supplied for this adaptation cover course sections 1.1 and 1.4, 2.1, 3.2–3.3, 4.1–4.4, 5.2–5.5, 6.1–6.3, 7.1–7.5, and 10.6. No canonical public course URL was supplied with those excerpts.

Concepts carried into the framework include opportunity prioritization; outcome and baseline definition; evidence levels and value claims; evidence-led Continue/Revise/Pause/Stop/Expand decisions; role ownership, governance, handoffs and escalation; adoption barriers and 30/60/90 planning; current-workflow mapping; AI–human responsibility boundaries; build readiness; and a concrete next action.

The implementation reorganizes these concepts into F.I.E.L.D. stages, artifact IDs, templates, gates, and runtime-specific agent instructions. The course is a methodology source, not an affiliation, endorsement, or claim that OpenAI authored or maintains F.I.E.L.D. See the [artifact flow](artifact-flow.md) for how the artifacts connect and live in a workspace.

## Spec Kit as an installer and workflow reference

[GitHub Spec Kit](https://github.com/github/spec-kit) is a reference for the product shape of F.I.E.L.D.: a CLI initializes a project, lets the user choose an agent integration, and installs project structure, templates, scripts, and agent-facing files. Its documentation also separates terminal installation from agent-side skills and workflows.

Useful upstream references:

- [Installation and agent integration selection](https://github.com/github/spec-kit/blob/main/docs/installation.md)
- [Quickstart and recommended process](https://github.com/github/spec-kit/blob/main/docs/quickstart.md)
- [Core project structure](https://github.com/github/spec-kit/blob/main/docs/overview/core.md)
- [Customization with extensions, presets, and workflows](https://github.github.io/spec-kit/how-to/customization.html)
- [Workflow overview](https://github.github.io/spec-kit/workflows/overview.html)

F.I.E.L.D. adapts the installer flow, agent selection, project-local assets, reusable scripts, and explicit review points. F.I.E.L.D.'s stages and artifacts are designed for forward-deployed AI work: mission framing, operational discovery, intervention design, bounded launch, and delivery/operations. They are not a copy of Spec Kit's software feature specification lifecycle.

## Anthropic research articles

- Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). Relevant concepts: initializer, prioritized work list, incremental sessions, persistent progress notes, clean handoff, and verification. F.I.E.L.D. maps these to engagement initialization, .field records, bounded next actions, and evidence-based completion.
- Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps). Relevant concepts: planning, chunking when useful, structured handoffs, independent evaluation when valuable, and simplifying by measuring one change at a time. F.I.E.L.D. treats orchestration and evaluation as optional, evidence-driven complexity.

These are Anthropic research articles, not peer-reviewed academic papers.

## FDE practice inspirations

- [FDEOps](https://github.com/suboss87/FDEOps): modular task skills, a coordinator, persistent customer memory, traceable client-facing artifacts, and using only the process the engagement needs.
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os): stage/artifact contracts, gates, representative evaluations, production readiness, control loops, and asset distillation.

F.I.E.L.D. adapts ideas from these projects to its own bilingual method and starter. It is not a reimplementation of those repositories.

## Agent configuration references

- [Codex instructions guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [OpenCode instructions](https://opencode.ai/docs/instructions)
- [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Cursor agent best practices](https://cursor.com/blog/agent-best-practices)
- [Gemini CLI context files](https://geminicli.com/docs/cli/gemini-md/)

Verify vendor conventions when changing adapters. Distinguish agent runtime from the model/provider it uses.
