# Design references and attribution

FIELD is an independent project, not affiliated with or endorsed by the sources below. It adapts concepts and public examples; it does not claim their code, names, or methods.

## Anthropic research articles

- Justin Young, Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents). Relevant concepts: initializer, prioritized work list, incremental sessions, persistent progress notes, clean handoff, and verification. FIELD maps these to engagement initialization, .field records, bounded next actions, and evidence-based completion.
- Prithvi Rajasekaran, Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps). Relevant concepts: planning, chunking when useful, structured handoffs, independent evaluation when valuable, and simplifying by measuring one change at a time. FIELD treats orchestration and evaluation as optional, evidence-driven complexity.

These are Anthropic research articles, not peer-reviewed academic papers.

## FDE practice inspirations

- [FDEOps](https://github.com/suboss87/FDEOps): modular task skills, a coordinator, persistent customer memory, traceable client-facing artifacts, and using only the process the engagement needs.
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os): stage/artifact contracts, gates, representative evaluations, production readiness, control loops, and asset distillation.

FIELD adapts these ideas to its own bilingual method and starter. It is not a reimplementation of either repository.

## Agent configuration references

- [Codex instructions guide](https://developers.openai.com/cookbook/examples/gpt-5/codex_prompting_guide)
- [OpenCode instructions](https://opencode.ai/docs/instructions)
- [GitHub Copilot custom instructions](https://docs.github.com/en/copilot/reference/custom-instructions-support)
- [Cursor agent best practices](https://cursor.com/blog/agent-best-practices)
- [Gemini CLI context files](https://geminicli.com/docs/cli/gemini-md/)

Verify vendor conventions when changing adapters. Distinguish agent runtime from the model/provider it uses.
