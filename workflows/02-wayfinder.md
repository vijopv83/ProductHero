# `/wayfinder` — multi-session decision map

## Trigger
Use for a greenfield or existing product effort whose destination is known but whose route is not, and which is too large to resolve in one focused session. Do not use it for a small, well-scoped change.

## Plan, do not build
Wayfinder is a planning-only workflow.
Wayfinder resolves decisions required before implementation. It does not implement product features or turn every decision ticket into a coding task. Once the decision map is clear, hand off to `/plan`, then normal implementation.

## Map structure
Maintain `wayfinding/MAP.md` as a low-resolution index with four sections:
1. **Destination** — what artifact or decision marks completion.
2. **Decisions so far** — one-line outcome plus link to the canonical decision ticket/ADR.
3. **Fog / not yet specified** — uncertainties that are visible but cannot yet be phrased as a precise question.
4. **Out of scope** — explicitly excluded work; do not allow it to drift back into scope without a change request.

Each decision lives in exactly one ticket under `wayfinding/decisions/`; the map links to it rather than duplicating details. Use human-readable ticket names, stable IDs and explicit blocking dependencies. The active frontier is open, unblocked decisions.

## Decision-ticket types
- `grilling` (HITL): a decision the user/domain owner must settle through `/grill-me`.
- `prototype` (HITL): a question requiring a visual or behavioral experiment; resolve with `/experiment` and attach the artifact.
- `research` (AFK-capable): a question blocked by external evidence; resolve with `/research`. If delegation is unavailable, perform it sequentially.
- `task` (HITL or agent): manual access, sample data or setup needed to unblock a decision. It is not an implementation story.

## Workflow
1. Agree the destination and boundaries.
2. Inspect the existing project and identify unknowns, constraints and known decisions.
3. Create decision tickets; order them by dependency and risk.
4. Mark each ticket's owner/mode, blockers, acceptance condition and evidence needed.
5. Resolve one ticket at a time. Do not let the agent answer a human-owned decision on the user's behalf.
6. Promote newly clarified questions from Fog into tickets; close out-of-scope items explicitly.
7. When no required decision remains open or blocked, publish a decision summary and transition to `/plan`.

## Tracker support
Use GitHub/GitLab issue tracker only when the project has one configured and authorized. Otherwise use local Markdown. Never claim to create remote issues without tool access and successful confirmation.

## Done when
The destination is explicit; all required decisions are resolved or explicitly accepted as assumptions with owners; unresolved risks are visible; scope exclusions are stable; implementation can be planned without hidden product decisions.
