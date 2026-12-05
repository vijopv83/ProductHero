# Context engine

## Operating modes

Quick: minor approved non-behavioral changes; standard: scoped feature; deep: complex workflows; comprehensive: new/import/major redesign/full audit; maintenance: ProductHero changes. Classification is the agent's responsibility; use the stricter mode if scope is uncertain. Initial per-stage skill-context estimates are 4,000/10,000/20,000/40,000/40,000 tokens, not host limits. Plan lists full-reference estimates; it does not load them into model context. Required controls always win. Quick plans also provide starting-section hints and estimated starting tokens; read additional sections whenever applicable. Over-budget: narrow to relevant sections, avoid duplicate reads, split stages and escalate budget rather than omit required controls.

## Retrieve only the necessary evidence

Run from installed skill root, using authorized terminal:
- `python3 scripts/context_engine.py plan --mode quick --intent improve --stage build`
- `python3 scripts/context_engine.py plan --mode deep --intent build --stage design --with domain --with enterprise`
- `python3 scripts/context_engine.py headings references/ui-ux/lifecycle.md`
- `python3 scripts/context_engine.py section references/ui-ux/lifecycle.md "Preserve, remediate, retest"`
- `python3 scripts/context_engine.py records capabilities/registry.json CAP-042 CAP-136`
- `python3 scripts/context_engine.py records references/ui-ux/audit-catalog.json UI-01-01`

Use paths/sections/record IDs and actual source ranges; no full catalogue or cookbook dump for a single lookup. Whole package verification runs scripts locally; use `scripts/verify_package.py --mode core --base-ref PRIOR_SHA --report new-report.json --compact` for concise successful console output, full retained report details and unchanged failures. Never discard failed, blocked or mandatory findings. For existing applications use Git diff, inspect dependencies, preserve baseline and verify protected behavior. Do not regenerate unrelated code; do not omit impacted tests just because source is unchanged. The planner is advisory and does not discover all domain rules; select supplements and consult [task routing](task-routing.md) whenever applicable. The current stage is not the whole workflow. For approved builds advance through every applicable stage and verify before delivery.

## Checkpoint and context reuse

Use [checkpoint template](../templates/context/checkpoint.json) only in an authorized private product workspace; no auto-write, network, installation or sync. Record approved decision IDs, unresolved questions, source revision, dirty state, relevant reference hashes, tests and evidence paths, next stage and protected scope; no credentials, customer data or raw logs. Read prior checkpoint and revalidate revision, relevant hashes and dirty changes before reuse. Use the actual product Git SHA and clean/dirty status from Git: `python3 scripts/context_engine.py checkpoint-check /private/path/checkpoint.json --revision FULL_GIT_SHA --dirty-state clean`. Populate reference_hashes with path and sha256 from the planner; REVALIDATE means reopen affected source. MATCHED_REFERENCES is not acceptance or proof of complete scope. A remembered summary does not replace source or evidence. Use one canonical record, update only impacted facts; rehydrate after context compaction. Keep checkpoints out of the public skill repo. On revision mismatch or incomplete coverage, reopen affected source. Plan hashes refer to decoded UTF-8 text, not Git blob IDs.

## Measurement

File bytes divided by four (rounded up) is only a heuristic, potentially inaccurate for code/JSON. The CLI rejects over-limit section/record output rather than truncating controls. Plan budget is advisory; cannot enforce arbitrary Codex reads, cache or host usage. Record actual matched baseline/candidate telemetry for identical model, effort, fixture, initial conversation and task acceptance. Use the same host's input, cached input, output, reasoning if exposed, tool calls, elapsed time and test results; do not sum overlapping fields. `python3 scripts/context_engine.py benchmark matched-usage.json` computes input-token reduction from provided measurements, not automatic Codex billing. See [evaluation protocol](../evals/token-efficiency-evals.md). No savings claim without matched execution.
