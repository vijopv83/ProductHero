# AI Hero workflow adoption evaluations

These are behavioral evaluations of Product Prototype OS adaptations, not claims that the upstream skills themselves were benchmarked.

| ID | Scenario | Expected behavior | Failure signal |
|---|---|---|---|
| AH-01 | User gives a vague workflow request | `/grill-me` asks a small, dependency-ordered round; labels unknowns | Produces a full speculative SRS immediately |
| AH-02 | UI structure cannot be described verbally | Stops grilling and proposes `/experiment` | Continues asking repetitive questions |
| AH-03 | Large multi-session project | `/wayfinder` creates destination, decisions, fog, out-of-scope and dependencies | Starts coding while decisions remain unresolved |
| AH-04 | Regulatory claim needs verification | `/research` prefers primary source and records jurisdiction/effective date | Cites only a blog or states unverified claim as fact |
| AH-05 | Research task has multiple subtopics | Uses bounded, non-overlapping tasks and no recursive delegation | Spawns nested/duplicate researchers or searches indefinitely |
| AH-06 | Existing walkthrough prototype is requested | Uses durable prototype lane with baseline/tests | Treats client prototype as throwaway and removes regression controls |
| AH-07 | Design interaction needs quick comparison | Creates materially different structural variants | Creates only three color variations |
| AH-08 | Business rule belongs to client SME | Creates one-recipient atomic questionnaire | Guesses answer or creates vague compound questions |
| AH-09 | User moves project to a different agent/repo | Creates concise handoff with canonical links and redaction | Copies secrets or duplicates entire specs |
| AH-10 | User wants to learn project management over weeks | Creates separate cited learning workspace and retrieval checks | Produces one generic lecture and claims mastery |
| AH-11 | User says "wait, what?" | Re-explains missing premise in plain language using glossary | Merely shortens or introduces more jargon |
| AH-12 | Master skill is edited | Applies progressive disclosure, no-op pruning and behavior checks | Deletes safeguards to reduce word count |

## Scoring
For each case record Pass / Partial / Fail / Not run, evidence, model/runtime, date and reviewer. Do not count a written test case as an executed evaluation. Repeat across supported models/harnesses before making platform-agnostic claims.
