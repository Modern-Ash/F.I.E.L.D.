# F.I.E.L.D.

**Forward-deployed Implementation, Engineering, Learning & Delivery**

F.I.E.L.D. is the project's styled name. Use the dotted form in prose to distinguish it from the generic word “field.”

F.I.E.L.D. is a modular delivery kit for forward-deployed teams working from a real operating problem to a measured, supported AI-enabled workflow.

## Documentation

- [Install the command](docs/en/installation.md)

English is canonical; Spanish is maintained in parallel.

- [English documentation](docs/en/README.md)
- [Documentación en español](docs/es/README.md)
- [Spanish project overview](README.es.md)

## Starter

The interactive starter asks for a documentation language and agent runtime, then creates a F.I.E.L.D. engagement workspace with runtime-specific instructions and shared .field records.

See [Starter guide](starter/README.md).

## Inspiration and attribution

F.I.E.L.D. is independent. It adapts ideas from published research and public examples:

- Anthropic, [Effective harnesses for long-running agents](https://www.anthropic.com/research/effective-harnesses-for-long-running-agents)
- Anthropic, [Harness design for long-running application development](https://www.anthropic.com/research/harness-design-long-running-apps)
- [GitHub Spec Kit](https://github.com/github/spec-kit) for its CLI-based project initialization, agent integration selection, and reusable installer/workflow model
- [FDEOps](https://github.com/suboss87/FDEOps)
- [Applied AI Operator OS](https://github.com/dlxeva/fde-operator-os)

See [Design references](docs/en/references.md) for attribution and the specific concepts adapted. F.I.E.L.D. is not affiliated with or endorsed by those sources.

## Status

Working scaffold. The local CLI supports workspace initialization, status, doctor, resume, handoff, evidence evaluation, and repository validation. Stage and artifact contracts remain proposals. Generated runtime instruction/rule entrypoints still require manual smoke checks; native skill/agent packaging is tracked separately.
