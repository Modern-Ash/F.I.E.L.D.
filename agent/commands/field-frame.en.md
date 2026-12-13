---
name: field-frame
description: "F.I.E.L.D. stage F: turn a business priority or work problem into a framed mission, and prepare gate G0. Use it to start an engagement or revise its mission."
---

# field-frame — Frame the mission

Treat what the user wrote with this request as the starting input. If there is none, ask for the business priority and the work problem, then wait.

1. Run `field resume .` and follow `.field/coordinator.md`. Read `.field/mission.md` and any existing stage F artifacts. If the recorded stage is not F, tell the user and confirm they want to return to Frame.
2. **Ask before you create any file.** If the mission, scope, owner, or evidence question depends on something the user has not said, reply with up to five questions, only those whose answers would change one of them, and end your turn there. Do this even if you have no tool for asking or the session is not interactive: your reply is how you ask. Do not draft with assumptions instead. Skip the questions only if the user already answered them or said they have no more answers; then write Unresolved where the answer is missing. Offer proposed values and limit the rounds as steps 2 and 3 of "Stage work cycle" in `.field/coordinator.md` say. If the conditions for the "Light route" in that file are met, offer it here.
3. Draft **one artifact per turn**, in this order unless the user asks for another or for several at once. Write the answers into it with their source. Create it with `field artifact ID` if it does not exist; otherwise edit it in place.
   - `mission-brief`: business priority, operators affected, bounded scope, intended outcome, accountable owner, and evidence question.
   - `stakeholder-decision-map`: who contributes, who decides what, and how to escalate.
   - `opportunity-portfolio`: candidates compared by impact, effort, and confidence; at most three, as First, Next, and Later.
   - `value-hypothesis`: the observable change, its baseline and measure, and what would count as failure.
4. Draft from supplied information only. Start with the work; do not assume AI is the answer. Label each material claim Fact, Inference, Assumption, Proposal, or Unresolved, and replace every template placeholder, writing Unresolved where the answer is unknown.
5. Show the user what you wrote and what remains open. Ask who confirms it, now or once for the whole stage before the gate. Only when that person explicitly confirms this content, run `field confirm ID . --by "NAME" --note "ROLE OR SOURCE"`. If they do not, leave it unconfirmed and continue when the user agrees. If an artifact does not apply, propose leaving it out and, once a named person agrees, record it with `field skip`.
6. Run `field check .` and report the gaps. It checks structure only, so also compare the artifacts with each other: the owner, scope, and evidence question must agree.
7. Record the handoff. If the mission is ready for review, use `--status waiting_for_human`, `--gate G0`, and `--decision-owner` with the named owner when known.

G0 needs a specific opportunity, an accountable business owner or an explicit ownership gap, a bounded scope, and an answerable evidence question. Do not decide it. Next step: `field-gate`, with the person who decides.

[Español](field-frame.es.md)
