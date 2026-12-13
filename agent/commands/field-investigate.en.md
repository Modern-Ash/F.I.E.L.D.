---
name: field-investigate
description: "F.I.E.L.D. stage I: reconstruct how the work really happens and what evidence exists, and prepare gate G1. Use it after the mission is framed, or to revise the evidence."
---

# field-investigate — Investigate the work

**Entry:** A `go` for G0, plus `mission-brief` and, if they exist, `opportunity-portfolio`, `stakeholder-decision-map`, and `value-hypothesis`. Read those that exist. If an input is missing and was not skipped, or the previous gate has no `go`, tell the user what that leaves unsupported and ask whether to continue.

Follow "Stage work cycle" in `.field/coordinator.md`. In this stage:

- **Ask first** if the user has not said who does the work, where it starts and ends, or which source shows current performance.
- **Draft one artifact per turn**, in this order unless the user asks for another:
   - `operational-reality-map`: trigger, real steps, handoffs, exceptions, friction, and human judgment, as the people who do the work describe them.
   - `workflow-baseline`: measure, unit, period, source, method, and sample. Label estimates as estimates.
   - `evidence-ledger`: each material claim with its source, type, confidence, and limit.
   - `system-data-terrain`: systems, data, access limits, and dependencies. Do not infer policies.
- **Limit:** Do not design the solution yet, and do not present what one person said as observed fact.
- **Exit:** G1 needs workflow claims supported by the people who do the work, a baseline with visible limits, and recorded dependencies and evidence gaps. Do not decide it: use `field-gate` with the person who decides. After a `go`, the next procedure is `field-engineer`.
- **Go back** to stage F when the evidence changes the opportunity, the scope, or the owner. Agree on it with the user and record a handoff with `--stage F --gate G0`.

[Español](field-investigate.es.md)
