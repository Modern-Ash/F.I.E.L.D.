# Evidence-based evaluation

<!-- language-link -->
[Español](../es/evaluacion.md)

The evaluator checks contract metadata, artifact registration, locale, stage alignment, evidence IDs, and requirement references. Optional qualitative findings come from a separate evaluator role and must cite evidence.

Run:

```sh
field evaluate PACKET.json --workspace PATH
```

The packet supplies artifact ID/path/version, locale, evaluator metadata, decision owner, evidence entries, findings, and revision cycle. Missing findings or unsupported references become `unknown`. A `pass` or `fail` without a valid evidence ID is downgraded to `unknown`.

The command writes a versioned record under `.field/evaluations/` and refuses to overwrite one. Use `--previous PATH` to continue a review cycle. The configured maximum is three; unresolved work after that recommends Pause.

Recommendations can be Continue, Revise, Pause, or Stop. The evaluator does not set Approved or change artifact status. The named human decision owner retains approval authority. Checks validate supplied references, not source truth or semantic sufficiency; no model/API call or customer data is required.

See the [synthetic example](../../examples/evaluator/sample-packet.json) and [evaluator instructions](../../agent/evaluator.en.md).
