# Native engineering discipline

ProductHero owns this workflow. Read before behavioral changes, refactors, debugging and code review. No external skill calls, installation, hooks, hosted review or external agent delegation. Execute sequentially with authorized local tools and existing test infrastructure. Approved specifications, financial and regulatory controls, permissions, accessibility, protected tests and human release authority take precedence.

## 1. Think before implementation; right-size the process

Classify requests as read-only, trivial non-behavioral, behavioral, investigative or material. A clear typo needs inspection, a minimal edit and diff verification, not a full design meeting. A change to contractual, consent or financial meaning is not trivial. Never skip applicable mandatory checks.

Inspect source, behavior, project instructions, decisions, baseline and tests before asking questions. State the intended outcome, material assumptions, inconsistencies, alternatives and consequences. Reuse known decisions. Ask only unresolved questions affecting correctness, cost, controls or irreversible actions. For reversible low-risk choices, record the assumption and risk; do not silently resolve ambiguous financial rules, permissions or regulatory requirements. Offer the simpler sufficient approach. Do not infer approval from silence.

## 2. Plan, protect and execute

Use /plan before material changes. Split approved scope into independently verifiable slices with task and requirement/change IDs, dependencies, allowed files, expected behavior, fixtures, test commands, expected failure/pass, affected/unaffected controls and rollback. Use the [plan template](../templates/engineering/implementation-plan.md) and [execution ledger](../templates/engineering/execution-ledger.md) for multi-step work; keep small plans inline. Store filled records in the product repository. Obtain applicable scope and design approval before implementation.

Inspect Git status, current branch, baseline revision, existing worktree and untracked files. Protect user edits. Use already authorized isolation or obtain consent for a new branch/worktree when needed. No automatic nested worktrees, stash, reset, deletion or cleanup. If Git is unavailable, use an authorized local snapshot and disclose limitations. Run applicable baseline tests before editing and record pre-existing failures separately.

Use the minimum sufficient implementation. Match project patterns and dependencies; avoid speculative features, settings, abstractions, frameworks, broad formatting or unrelated refactors. Remove only unused code introduced by your own change. Report pre-existing dead code separately. Each changed file and meaningful diff hunk must trace to approved scope, including required tests and generated docs.

Proceed sequentially through approved tasks without repeated permission prompts. Update ledger with actual evidence after each slice; log reversible deviations and their consequences. Stop on material ambiguity, changed scope, unexpected user edits, unresolved mandatory failures, security-sensitive or destructive actions, or authorization boundaries. No silent dependency installation or external skill calls.

## 3. Test-first behavior changes — /tdd

Red → Green → Refactor:
- Red: write a focused behavioral test linked to acceptance criteria; run against unchanged implementation and observe failure for the intended reason. A missing browser, syntax error, invalid fixture or setup failure is not valid Red. Correct the harness or mark BLOCKED.
- Green: implement only enough behavior to satisfy the test, then run the same test and observe its pass. Do not weaken assertions, substitute mock-only checks or fake success.
- Refactor: simplify within scope and rerun focused and impacted protected tests. For behavior-preserving refactors, establish passing baseline characterization first and compare after.
- Record commands, revision, fixtures, expected/actual outcomes, exit status, test IDs and evidence.

Disposable experiments, generated artifacts and non-behavioral documentation may need alternative checks; document why TDD is not applicable. Durable interactive prototypes require behavioral verification. If execution is unavailable, disclose NOT RUN/BLOCKED and seek an approved alternative verification plan; never claim TDD or completion. Never delete existing work to enforce test-first.

## 4. Root-cause investigation — /debug or /improve

Record symptom, expected behavior, exact reproduction, logs, environment, fixtures, baseline and recent changes. Trace input, validation, state and output to the first divergence. Compare working and failing paths. Use sanitized diagnostics; do not expose secrets or client records.

Classify application defect, test/harness defect, environment/dependency blocker, ambiguous requirement or unresolved. A test failure alone does not prove an application defect. Form one falsifiable hypothesis at a time; run a discriminating check before changing implementation. Avoid arbitrary sleeps, retries, suppressed exceptions or weakened assertions. After three unsuccessful hypotheses, reassess the approach and report evidence before changing architecture or scope. Distinguish suspected cause, confirmed cause and temporary mitigation. Once supported, add reproducing regression, perform test-first fix, verify original symptom and neighboring controls.

## 5. Review — /code-review

Read-only review unless fixes are separately approved. First check specification compliance: acceptance IDs, business rules, permissions, numeric precision, state transitions, contracts, protected behavior and coverage. Second check engineering quality: correctness, simplicity, consistency, security, accessibility, maintainability, performance and tests. Record severity, file/line or test evidence, user/business impact, remediation and acceptance check. Keep both passes separate. A separate local reviewer is optional only if authorized and available; otherwise label self-review. Never invent independence. Mandatory violations block completion; visual preference does not override requirements.

Evaluate received feedback against approved requirements and actual implementation. Accept, reject with technical evidence, or mark unclear. Escalate conflicting feedback rather than blindly applying it. Verify each approved correction. Never edit during a read-only review.

## 6. Fresh verification and safe integration — /verify

Identify checks proving each completion claim. Execute against exact candidate revision, read output and exit code, record results and coverage. Rerun affected checks after the final change. Distinguish PASSED, FAILED, BLOCKED, SKIPPED, NOT RUN and MANUAL. Static results are not browser or functional evidence; passing tests are not regulatory compliance or UAT. No stale test evidence or fictional success. Drafts can remain for review with gaps, not release-ready.

Inspect final diff, changed files, test evidence, traceability and outstanding issues. Present authorized integration choices: retain branch, prepare PR, or merge only with explicit approval and mandatory gates passed. Confirm target base and rollback reference; no automatic merge, push, publish or worktree deletion. Follow /release and the existing approval gates. End with the four-part run report.

## 7. Measure outcomes

Compare actual baseline and candidate records: confirmed regressions, out-of-scope changes, reopened defects, verified acceptance coverage, harness failures, rework and execution time. Do not invent productivity improvements or sacrifice tests for speed. The [engineering evaluations](../evals/engineering-evals.md) are proposed agent-behavior scenarios, not executed benchmarks. Use identical fixtures and record host/model/tool availability.
