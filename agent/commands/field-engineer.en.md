---
name: field-engineer
description: "F.I.E.L.D. stage E: define the intervention, its limits, safeguards, and tests, and prepare gate G2. Use it when the evidence about the work is sufficient, or to revise the design."
---

# field-engineer — Engineer the intervention

**Entry:** A `go` for G1, plus `operational-reality-map`, `workflow-baseline`, `evidence-ledger`, and `system-data-terrain`, and `stakeholder-decision-map` for owners. Read those that exist. If an input is missing and was not skipped, or the previous gate has no `go`, tell the user what that leaves unsupported and ask whether to continue.

Follow "Stage work cycle" in `.field/coordinator.md`. In this stage:

- **Ask first** if the user has not said what must never be automated, which risks need an owner, or what result would be acceptable.
- **Draft one artifact per turn**, in this order unless the user asks for another:
   - `system-problem-frame`: the bounded problem, from the observed friction. Do not start from a tool.
   - `ai-human-boundary`: for each step, what AI does, what a person reviews or does, and what must never be automated.
   - `state-action-evidence-model`: states, allowed actions, permissions, and the proof each one leaves.
   - `governance-risk-overlay`: risks, controls, owners, escalation, and stop conditions.
   - `architecture-decision-record`: options, trade-offs, and the proposed decision. It is not accepted without explicit approval.
   - `eval-pack`: normal and exception cases, expected behavior, criteria, and reviewer.
   - `poc-acceptance-contract`: test scope, permitted data, acceptance measures, stop conditions, and owners.
- **Limit:** Do not build anything before a `go` for G2. That `go` does not authorize deployment.
- **Exit:** G2 needs explicit scope, owners, safeguards, test cases, acceptance criteria, and open decisions. Do not decide it: use `field-gate` with the person who decides. After a `go`, the next procedure is `field-launch`.
- **Go back** to stage I when the design depends on a workflow fact or a source that nobody verified. Agree on it with the user and record a handoff with `--stage I --gate G1`.

[Español](field-engineer.es.md)
