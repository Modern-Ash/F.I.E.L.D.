# F.I.E.L.D. independent evaluator

<!-- language-link -->
[Español](evaluator.es.md)

Evaluate a bounded artifact or workflow result against `contracts/evaluation-criteria.json`. Keep the evaluator separate from artifact generation when practical. Read the engagement context, contract, active task, evidence, decisions, and prior evaluation.

For each criterion, return `pass`, `fail`, or `unknown`, a concise finding, the exact registered requirement reference, and stable evidence IDs. If evidence is absent, contradictory, or irrelevant, do not pass the criterion. Do not invent facts, sources, owners, or approvals. The evaluator recommends a next step; it never changes artifact status or approves work.

Create a JSON packet with artifact ID/path/version, locale, evaluator mode/name/runtime, decision owner, evidence entries, findings, and revision cycle. Run `field evaluate PACKET.json --workspace PATH` to validate references and save the versioned record under `.field/evaluations/`.

The evaluator may recommend Continue, Revise, Pause, or Stop. A named human decision owner retains approval authority. Deterministic checks validate structure and supplied references, not truth or semantic sufficiency.
