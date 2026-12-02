# `/research` — bounded, cited research

## Trigger
Use when a decision depends on facts outside the project workspace: regulation, standards, vendor capabilities, product documentation, market facts, pricing, API behavior, technical feasibility or competitor evidence.

## Research contract
1. Define the exact decision question, scope, geography/jurisdiction, entity or product applicability, version/date window, exclusions and required output before searching.
2. Set a stop condition: answer the named questions, cover the required source classes, and stop when additional sources are no longer changing the conclusion or the agreed time/source budget is reached. Do not perform open-ended browsing.
3. Prefer sources that own the fact: regulator/legislation/standard, official product/API documentation, vendor release notes, source code, contract/filing, first-party customer evidence. Use secondary sources for context or discovery when primary evidence is unavailable; label them as secondary.
4. Verify important claims against the original source. Record title, publisher, URL, publication/effective date, access date, version, jurisdiction, applicability, exact supported claim and confidence. A citation is not proof if the source does not support the statement.
5. Separate **fact**, **source statement**, **interpretation**, **estimate**, **assumption** and **unknown**. Record conflicting evidence and source limitations.
6. Write one concise Markdown report to `research/<topic>-YYYY-MM-DD.md`; update `research/INDEX.md` with owner, status, scope, date and review/expiry trigger. Do not duplicate full research in the chat; summarize and link to the report.
7. Keep research separate from decisions. Put durable choices in `spec/decisions.md` or `docs/adr/`; research is dated evidence and can become stale.
8. Re-read a research report before reuse. Check whether its date/version/market has changed; mark stale or superseded rather than silently relying on it.

## Delegation safety
If the runtime supports independent research agents, delegate only bounded, non-overlapping questions. Maximum one delegation level; a worker must not spawn more workers. Use one consolidated report and deduplicate sources. Do not parallelize a small question. If subagents are unavailable, work sequentially and state that no agents were spawned. Never imply background work continues after the session unless the runtime confirms it.

## Done when
The report answers the decision question, all material claims have traceable evidence, contradictions/unknowns are visible, the stop condition is met, and the report has a freshness/review trigger.
