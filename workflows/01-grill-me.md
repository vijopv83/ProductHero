# `/grill-me` — guided decision interview

## Trigger
Use when the user has a vague product idea, feature request, business decision or workflow and the missing information is primarily in the user's own knowledge or judgement.

## Do
1. Start in discovery mode, not implementation plan mode. Reuse known project facts and decisions; do not ask the user to repeat them.
2. State the decision that this conversation must settle.
3. Ask a small round of high-value, non-compound questions (normally 2–4). Order questions by dependency: actor/problem/outcome before solution details; business policy before UI details.
4. For each answer, identify what it resolves and what uncertainty remains. Challenge contradictions, hidden assumptions, weak evidence and scope drift respectfully.
5. Keep the user as decision owner. Do not treat "yes", "okay" or silence as approval of a material choice unless the choice is explicit.
6. Use explicit labels: confirmed, user assumption, inference, external fact needed, stakeholder answer needed, prototype needed, unresolved.
7. Stop asking when the decision frontier is clear enough to propose options. Summarize the choices and trade-offs, then ask for the decision/approval needed to proceed.

## Route away when talking cannot settle it
- External fact or current market/regulatory/API behavior: `/research`.
- Knowledge held by a client, executive, operations expert or vendor: `/to-questionnaire`.
- Visual, interaction or state-model question that needs something to react to: `/experiment`.
- Large multi-session effort with unclear route: `/wayfinder`.

## Done when
The decision, rationale, owner, confidence, assumptions, unresolved questions and next action are explicit. Persist material approved decisions to `spec/decisions.md` or an ADR; do not store an unapproved guess as a decision.

## Guardrails
Do not optimize for question count. Avoid a forty-question interrogation when a prototype or targeted external check would settle the issue faster. If the user says "I don't know", record it as unknown and route appropriately.
