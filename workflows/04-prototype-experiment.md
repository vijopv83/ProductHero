# `/experiment` and `/prototype` — two distinct prototype tracks

The word prototype is ambiguous. Always choose and label one of these tracks.

## Track A: `/experiment` — throwaway learning artifact

### Trigger
A question cannot be settled by discussion or research: interaction feel, page structure, workflow state, calculation behavior, event sequence or competing design concepts.

### Rules
- Start with one explicit question and a falsifiable observation/decision criterion.
- Build the smallest runnable artifact that makes the question observable.
- For logic/state questions, use a self-contained HTML page with labelled state, free-play controls and guided scenarios. Keep core state transitions in small pure functions where practical.
- For visual questions, create materially different structural variants (not just color swaps) on the same route, with realistic data density and relevant states.
- Use synthetic data. No production secrets, real customer records, real integrations or implied security.
- Avoid production hardening, generalized abstractions, real persistence and unrelated feature work.
- Record the result as a decision/ADR with the question, variants, observation, verdict, limitations and next action.
- If Git is available, keep the experiment on `experiments/<slug>` or a disposable branch; do not merge throwaway scaffolding into the production branch. Preserve the artifact as evidence while useful, and archive/delete it only under the project's retention policy.

## Track B: `/prototype` — durable stakeholder walkthrough prototype

This is the Product Prototype OS's normal deliverable. It is not throwaway.
- Keep it in the project's versioned prototype/site path.
- Maintain approved feature IDs, requirements, business rules, three themes, resettable synthetic scenarios, docs and browser regression tests.
- Preserve prior approved functionality and use change impact analysis.
- Make it suitable for client, developer and tester walkthroughs and static GitHub Pages deployment.
- Label simulated roles, calculations, integrations and AI behavior honestly.

## Route
Use `/experiment` to answer a design/logic question. Use `/prototype` to deliver or extend the persistent walkthrough artifact. Use `/improve` for a defect or change in an existing durable prototype; do not use an experiment to mask a production bug.

## Done when
The original question is answered with evidence, the artifact's track is labelled, and the resulting decision is recorded. Durable prototype releases additionally pass their full quality gates.
