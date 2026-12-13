---
name: field-launch
description: "F.I.E.L.D. stage L: run the smallest authorized test, record its results, and prepare gate G3. Use it when the design is ready to test, or to test again."
---

# field-launch — Launch a bounded loop

**Entry:** A `go` for G2, plus `poc-acceptance-contract`, `ai-human-boundary`, `governance-risk-overlay`, `eval-pack`, and `workflow-baseline`. Read those that exist. If an input is missing and was not skipped, or the previous gate has no `go`, tell the user what that leaves unsupported and ask whether to continue.

Follow "Stage work cycle" in `.field/coordinator.md`. In this stage:

- **Ask first** if the user has not said who takes part in the test, which data is permitted, or who can stop it.
- **Draft one artifact per turn**, in this order unless the user asks for another:
   - `minimum-viable-loop`: the smallest end-to-end test, with human review, exceptions, logging, and rollback.
   - `case-replay-pack`: versioned cases with source and expected result, using synthetic or approved data only.
   - `evaluation-results`: the observed result for each criterion, the failures, and the limits. Include only tests that were run.
   - `field-signal-log`: dated signals from the people who use it, with observation separate from interpretation.
   - `adoption-plan`: target behavior, main barrier, support, and measures.
   - `pilot-decision`: results against the baseline and the acceptance criteria, and a recommendation. It is not an approval.
- **Limit:** Stay within the users, data, and limits of the acceptance contract. If a stop condition is met, stop the test and tell its owner.
- **Exit:** G3 needs results compared with the baseline and the acceptance criteria, visible failures and limits, and a recommendation: Revise, Pause, Stop, Continue, or Expand. Expanding needs separate approval. Do not decide it: use `field-gate` with the person who decides. After a `go`, the next procedure is `field-deliver`.
- **Go back** to stage E when a check fails because of the design, or a safeguard does not work. Agree on it with the user and record a handoff with `--stage E --gate G2`.

[Español](field-launch.es.md)
