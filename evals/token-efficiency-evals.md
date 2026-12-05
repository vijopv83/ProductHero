# Token efficiency acceptance (NOT RUN)

Baseline: v1.9.5 at 45372dd8464a8c4967c0baf429c8ff116b22067e. Candidate: v1.10.0. Run matched fresh Codex sessions with the same model, effort, fixture hash, permission/tool settings, task text and acceptance oracle. Use at least three runs per fixture, report median and range, and separate warm-cache tests. No private product data in public repo.

| Task | Acceptance | Target reduction in actual input tokens |
|---|---|---:|
| Approved label/spacing edit | exact scoped diff, protected behavior and targeted UI evidence | 50% |
| Add approval workflow | permissions, state transitions, negative and regression tests | 30% |
| New prototype | approved scope, local compiled daisyUI, three-theme parity and audit | 30% |
| Import existing app | preserved features, original baseline, impacted tests | 30% |
| Read-only audit | no application writes, evidence and applicable gates | 30% |
| Skill maintenance | all prior IDs retained, negative gates and independently reviewed matched behavioral acceptance | observe |

Capture task, model, fixture_sha256, source (actual host telemetry reference), baseline_input_tokens, candidate_input_tokens and acceptance_passed for each matched pair. Report cached tokens separately, output, reasoning if exposed, duration, tool calls, repeated reads and failed assertions. Savings are invalid if acceptance fails; run the full preservation gate separately. Structural budgets cannot substitute for measured tokens. Do not mark release-ready until all mandatory capability evidence is current and owner reviewed.
