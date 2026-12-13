---
name: field-deliver
description: "F.I.E.L.D. stage D: prepare operation, support, and transfer to the person who will operate the result, and prepare gate G4. Use it after the pilot decision, or to revise the transfer."
---

# field-deliver — Deliver, operate and learn

**Entry:** A `go` for G3, plus `pilot-decision`, `evaluation-results`, `field-signal-log`, `minimum-viable-loop`, and `governance-risk-overlay`. Read those that exist. If an input is missing and was not skipped, or the previous gate has no `go`, tell the user what that leaves unsupported and ask whether to continue.

Follow "Stage work cycle" in `.field/coordinator.md`. In this stage:

- **Ask first** if the user has not said who will operate it, who gives support, or when it must be turned off.
- **Draft one artifact per turn**, in this order unless the user asks for another:
   - `production-readiness-review`: reliability, security, data, support, and rollback, with evidence and named approvers.
   - `day-2-operations-plan`: owner, signals to monitor, review rhythm, maintenance, and retirement criteria.
   - `runbook`: normal operation, human checks, failures, recovery, and contacts.
   - `handoff-record`: what is transferred, known limits, support route, and the explicit acceptance of the person who receives it.
   - `expansion-roadmap`: possible next scopes with the evidence each one needs. Unapproved dates and scope stay as Proposal.
   - `asset-distillation-log`: what can be reused, with its source and permission.
- **Limit:** Do not deploy, grant access, or accept the transfer for anyone.
- **Exit:** G4 needs the explicit acceptance, by the person who will operate it, of responsibilities, support, monitoring, maintenance, and open conditions. Do not decide it: use `field-gate` with the person who decides. After a `go`, the engagement is done; new scope starts again with `field-frame`.
- **Go back** to stage L when operation shows a failure or a risk that was not tested. Agree on it with the user and record a handoff with `--stage L --gate G3`.

[Español](field-deliver.es.md)
