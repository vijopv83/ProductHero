# Project Planning Engine

Select `project-management` for a planning handoff, or `complete` for all applicable product artifacts. The existing six delivery modes and legacy generator are preserved. Planning is optional for complete: missing input generates planning-status.json with BLOCKED, never guessed estimates.

## Planning inputs

Use the `planning` object in [product.example.json](../templates/artifacts/product.example.json). Supply reviewed estimate basis, proposed/approved status, start date, working weekdays (Monday=0), holidays, sprint length, currency and minor-unit digits, resource pools with effective hours per working day and cost per hour in integer minor units, and tasks with stable TASK IDs. A task has one resource pool, one feature, one accountable owner, explicit predecessor task IDs, reviewed estimate basis, integer hours or three ordered PERT hours (optimistic, likely, pessimistic), optional per-task daily cap and priority, explicit test mappings, optional epic/story, consulted/informed parties. Use multiple tasks for multiple roles; avoid double counting resources across pools. Capacity must already reflect leave/meetings/utilization. Shared calendar only.

Milestones have stable MS IDs, task dependencies, acceptance text and optional target date. Optional other cost lines, contingency basis points, RAID entries and communication plan are explicit inputs. Actuals (percentage, hours, as-of date, evidence reference and optional actual cost) are supplied observations, not inferred from elapsed time. Plan approval requires approved product scope and actual approval reference; authenticity still needs human review. Retired task IDs retain explicit retirement reference.

```bash
python scripts/artifact_engine.py generate /private/product.json /private/plan-v1 --mode project-management
python scripts/artifact_engine.py verify /private/product.json /private/plan-v1
python scripts/artifact_engine.py generate /private/revised-product.json /private/plan-v2 --mode project-management --before /private/product.json
python scripts/export_artifacts.py /private/plan-v2 /private/office --formats xlsx
```

## Forecast semantics

- PERT expected effort = (optimistic + 4 x most likely + pessimistic)/6, rounded up to integer hours; do not treat as a probability interval.
- Nominal task duration = ceiling(effort / task daily cap). Dependency-only CPM uses finish-to-start whole working days and identifies zero total float. It does not consider shared resource constraints.
- Capacity forecast uses deterministic greedy daily allocation ordered by supplied priority, CPM float, then stable task ID. Tasks may be interrupted; successor starts no earlier than the next working day after predecessor finishes. Skip holidays/weekends; no same-day handoff, lags or optimization. Bounded to 3,660 calendar days and 1,000 tasks. Critical bars in Gantt denote CPM critical tasks only.
- Sprint allocation is forecast hours by resource and workday bucket, not a committed sprint backlog. Costs use explicit integer minor-unit rates times hours, plus nonlabor costs and rounded-up contingency. No tax, revenue or margin inferred.
- Baseline comparison recalculates both snapshots, checks task retirement, compares finish, workdays, effort, comparable currency budget and changed task schedules. Do not replan approved scope automatically. Actual effort/progress is shown only when supplied; no implied earned value.
- Traceability exposes unplanned features and unmapped tests. A trace link is not a test pass. Milestone forecast is not milestone acceptance.

## Outputs and limitations

Project-plan JSON and Markdown, Project charter, WBS, dependency-bearing schedule, separate dependency matrix, resource usage, sprint allocations, budget, milestones, RAID, RACI, communication, planned/actual tracking and requirement-task-test CSVs; local searchable Gantt HTML; optional planning XLSX sheets within product-register.xlsx; project and sprint execution prompts and previous-plan impact when supplied. All private generated artifacts are covered by deterministic manifest verification and optional allowlisted private packaging. Standard document exports are summaries requiring layout review. See artifact management for actual-application implementation prompt.

No automatic decomposition or estimate inference, individual leave calendars, resource optimization, Monte Carlo confidence, EVM, portfolio planning, actuals collection, Jira/Azure DevOps sync or deployment. These are separate enhancements. Use this forecast for decision support, not contractual dates. Review scope, resource availability and estimates with owners and verify actual implementation/tests separately.
