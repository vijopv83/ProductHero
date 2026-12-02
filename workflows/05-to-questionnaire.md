# `/to-questionnaire` — obtain answers from another person

## Trigger
Use when a decision is blocked by information held by a specific client, executive, domain expert, vendor, operations owner, compliance officer or colleague—not by the user or public research.

## Intake
Ask only:
1. Who will receive this questionnaire (role, expertise and relationship)?
2. What decision or facts must come back from them?
Ask for deadline or response format only if needed.

## Drafting rules
- Produce one questionnaire for one recipient; create separate versions for distinct recipients.
- Start with purpose and concise context so the recipient understands the decision being unblocked.
- Order questions by importance and group by topic.
- One idea per question; no compound questions or hidden assumptions.
- Provide an answer space or response field under each question.
- Explain why a question matters only when it could be misunderstood.
- Explicitly allow "unknown / not sure" and request evidence or source where relevant.
- End with an open catch-all question.
- Do not fabricate the recipient's answers or claim that the questionnaire has been sent.

## Output
`questionnaires/<recipient-role>-<topic>.md` with recipient, purpose, needed-by date (if supplied), questions, answer stubs and return instructions.

## Done when
Every unresolved stakeholder-owned question is assigned to the right recipient and can be answered without requiring the recipient to reconstruct the entire project.
