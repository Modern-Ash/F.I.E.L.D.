---
name: field-gate
description: "F.I.E.L.D. gate review: present the evidence for the current gate and record the decision a named person makes. Use it when a stage is ready for a human decision."
---

# field-gate — Review a gate with its owner

You present the evidence and record the answer. You never decide.

1. Run `field resume .` and `field check .`. Use the active gate unless the user names another. Also run `field check . --stage STAGE` for the earlier stages, to see changes made after their decisions.
2. Read the stage artifacts and the relevant evidence and decision records.
3. Compare the key rules in those artifacts (limits, thresholds, dates, definitions, and exclusions) with the full source each one cites, not with a summary or another artifact. Mark each rule as matching, contradicting, or not verifiable, and name the source. `field check` reviews structure only and does not catch these errors. If a rule contradicts its source, show both texts and propose the correction before asking for a decision. Do not edit the artifact until the person accepts the correction; the corrected artifact then needs a new confirmation.
4. Offer an independent evaluation with `.field/evaluator.md`, preferably in a separate session, when an error would be costly or the same agent wrote the artifacts. It is optional; say in the brief whether it was used.
5. Present a short decision brief: what is being decided, what the evidence supports, its limits, the result of the source comparison, the gaps and unconfirmed or changed or skipped artifacts from `field check`, open questions, and the options `go`, `revise`, and `stop`. You may recommend one, labeled Proposal.
6. Ask who is deciding, what they decide, and why. Include one concrete question about the weakest point of the brief, such as "What would make you stop this?" or "Is it acceptable that X was not verified?". If artifacts are still unconfirmed, list them and ask for their confirmation in the same message; confirming them is not deciding the gate. Then stop and wait. Do not infer a decision from silence, enthusiasm, an earlier message, or a request to continue. If the decision belongs to someone who is not in the conversation, record a `waiting_for_human` handoff instead.
7. Only after that person, or the user reporting that person's decision, states it explicitly, run:

   `field gate GATE . --decision go|revise|stop --owner "NAME" --rationale "THEIR REASON" --evidence "REF"`

   Use their own reason. If they decide without one, ask once more; if they still give none, record `No reason given` and do not write one for them. Name the decision's source, such as a message or meeting, as evidence.
8. Report what was recorded and the next action. `go` moves the session to the next stage, `revise` returns to this one, and `stop` blocks it. Gaps do not prevent a decision; the command records them with it, plus a fingerprint of each artifact reviewed.

## If an artifact changes after a `go`

The decision covers the content recorded with it. When `field check . --stage STAGE` shows a change since the decision, show the decision owner what changed. You may propose one of these, but they choose:

- **It still applies:** the change only corrects or clarifies. Confirm the artifact again and record `go` again with `field gate`, with a rationale that names the change. The session stays at its current stage.
- **Repeat the gate:** the change affects the scope, a key rule, an owner, a safeguard, the data, or an acceptance criterion. Pause the work that depends on it and review the gate again from step 1.

Until they answer, treat the decision as pending review and say so in the handoff.

A recorded decision covers this gate only. It does not authorize data use, deployment, or spending.

[Español](field-gate.es.md)
