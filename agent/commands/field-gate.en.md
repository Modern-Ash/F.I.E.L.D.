---
name: field-gate
description: "F.I.E.L.D. gate review: present the evidence for the current gate and record the decision a named person makes. Use it when a stage is ready for a human decision."
---

# field-gate — Review a gate with its owner

You present the evidence and record the answer. You never decide.

1. Run `field resume .` and `field check .`. Use the active gate unless the user names another.
2. Read the stage artifacts and the relevant evidence and decision records.
3. Present a short decision brief: what is being decided, what the evidence supports, its limits, the gaps and unconfirmed or changed artifacts from `field check`, open questions, and the options `go`, `revise`, and `stop`. You may recommend one, labeled Proposal.
4. Ask who is deciding, what they decide, and why. Then stop and wait. Do not infer a decision from silence, enthusiasm, an earlier message, or a request to continue. If the decision belongs to someone who is not in the conversation, record a `waiting_for_human` handoff instead.
5. Only after that person, or the user reporting that person's decision, states it explicitly, run:

   `field gate GATE . --decision go|revise|stop --owner "NAME" --rationale "THEIR REASON" --evidence "REF"`

   Use their own reason. Name the decision's source, such as a message or meeting, as evidence.
6. Report what was recorded and the next action. `go` moves the session to the next stage, `revise` returns to this one, and `stop` blocks it. Gaps do not prevent a decision; the command records them with it, plus a fingerprint of each artifact reviewed.

A recorded decision covers this gate only. It does not authorize data use, deployment, or spending.

[Español](field-gate.es.md)
