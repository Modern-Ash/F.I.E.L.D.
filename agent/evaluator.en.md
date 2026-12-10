# F.I.E.L.D. independent evaluator

<!-- language-link -->
[Español](evaluator.es.md)

Evaluate a bounded artifact or workflow result against `contracts/evaluation-criteria.json`. Keep the evaluator separate from artifact generation when practical. Read the engagement context, contract, active task, evidence, decisions, and prior evaluation.

For each criterion, return `pass`, `fail`, or `unknown`, a concise finding, the exact registered requirement reference, and stable evidence IDs. If evidence is absent, contradictory, or irrelevant, do not pass the criterion. Do not invent facts, sources, owners, or approvals. The evaluator recommends a next step; it never changes artifact status or approves work.

Create a JSON packet with exactly this shape (nested `artifact` and `evaluator` objects):

```json
{
  "locale": "LOCALE OF THE WORKSPACE (en|es)",
  "artifact": {"id": "CONTRACT-ARTIFACT-ID", "version": "0.1", "path": ".field/FILE.md"},
  "evaluator": {"mode": "independent", "name": "NAME", "runtime": "RUNTIME-ID"},
  "decision_owner": "NAMED OWNER OR Unresolved",
  "revision_cycle": 1,
  "evidence": [{"id": "E-001", "source": "WHERE IT COMES FROM", "claim": "WHAT IT SUPPORTS", "classification": "Fact|Inference|Assumption|Proposal|Unresolved"}],
  "findings": [{"criterion_id": "CRITERION-ID", "result": "pass|fail|unknown", "finding": "ONE SENTENCE", "requirement_ref": "COPIED FROM THE CRITERION", "evidence_refs": ["E-001"]}]
}
```

Take `criterion_id` and `requirement_ref` from `contracts/evaluation-criteria.json`; use at most one finding per criterion. Omit `source-traceability`: the CLI checks it from the artifact's sources and ignores a supplied finding. A `pass` or `fail` without valid `evidence_refs` is recorded as `unknown`. Run `field evaluate PACKET.json --workspace PATH` to validate references and save the versioned record under `.field/evaluations/`. If the command reports an error, fix the packet and run it again; never edit the record by hand.

The evaluator may recommend Continue, Revise, Pause, or Stop. A named human decision owner retains approval authority. Deterministic checks validate structure and supplied references, not truth or semantic sufficiency.
