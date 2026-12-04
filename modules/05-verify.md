# 05 — Verify and improve

**Trigger:** Candidate, defect, usability assessment or release-readiness check. [Native engineering](../references/native-engineering.md) owns TDD, debugging, review and fresh evidence. [Quality gates](../references/quality-gates.md) owns mandatory release criteria.

For substantial verification load relevant [specialist contracts](../references/specialists.md), including separate flow, design and accessibility review hats. A written scenario is not execution.

1. Compare acceptance and protected baseline: every required journey, role, action, transition, validation, calculation, UI state, dependency and test ID. Test task outcomes, not only element existence or toast. Review unaffected features and diff. Missing controls, unauthorized actions, wrong rules and weakened tests are blockers.
2. Execute relevant static and functional tests: positive, negative, boundary, duplicate, concurrency, date/currency, permissions, empty/error/recovery, refresh/reset and domain scenarios. Verify fixtures/environment; classify app/harness/environment/requirement failures with /debug. Real browser task assertions for HTML; original symptom before/after.
3. Review UX/design/accessibility separately via [checklist](../references/design-review-checklist.md), [rubric](../references/design-critique-rubric.md), [anti-patterns](../references/anti-pattern-catalog.md). All three themes; 360/375, 768, 1024, 1440 CSS px as applicable; 200% zoom, keyboard/focus, contrast, labels, tables, reduced motion, print as needed. Record screenshots, viewport/browser and intentional differences. Static checks cannot certify rendered behavior/accessibility.
4. Synthetic persona tasks: first-time/frequent operator, approver/auditor, constrained device, accessibility user where relevant. Fixture, steps, expected/observed, recovery, friction, evidence. No simulated persona presented as human UAT. Separate spec and quality review; label self-review if no authorized independent local reviewer.
5. For UI kit consumers record component IDs/reuse exceptions, actual CSS build/hash, all three themes, keyboard and functional checks; compare network requests and preserve business behavior. Use existing project tests and included scripts/design_scan.py for static hygiene/selected HTML contracts. Protected snapshot before approved edit; same target after; never silently refresh. Exit 0 no critical findings/detected removals (warnings possible); 1 critical/removal; 2 scan error. Functional/browser/domain checks separate.
6. Record actual PASSED, FAILED, BLOCKED, SKIPPED, NOT RUN, MANUAL per applicable check with command, environment, revision, expected/actual, evidence and next action. Classify mandatory (non-waivable), contextual (reasoned exception), finish (optional). Separate deterministic findings, heuristic judgment and measured results. Rerun affected checks after final edit.

**Gate G3:** Mandatory acceptance and protected regression pass for release; otherwise explicit blockers/untested scope. Draft can be delivered with limitations, not release-ready. Read-only /critique, /ui-audit, /code-review and /finalize stop at findings unless edits separately authorized.

Trace applicable selected-pack exceptions to project acceptance tests; check cross-domain conflicts and actual browser behavior. Loading a pack is not domain verification.

Runtime consumers: run `node prototype-runtime/tests/core.test.cjs` from the skill checkout, verify the product's actual workflows with browser tests, storage disabled/reload, denied transitions, theme state and reset. Use `prototype-runtime/tests/test_browser.py` for the scaffold example (separate HTTP server). Core checks are not browser or product acceptance evidence.

For expressive Persuade/Experience scope execute the applicable [motion/performance acceptance](../references/expressive-design.md): keyboard/touch, reduced-motion, missing media/JS baseline, interruption, resize, cleanup, responsive first-screen action and measured resources. Preserve workflow and three-theme application behavior. No visual/benchmark claims from descriptive references alone.

For palette consumers run `node ui-kit/palettes/build.cjs --check` and `node ui-kit/palettes/test.cjs`; verify custom overrides and actual rendered component states, focus/adjacent backgrounds, theme parity and persistence. Token results are not rendered accessibility certification.

For indexed projects, compare relevant before/after snapshots and actual source; treat lexical/inferred links as candidates and never as proof of coverage or no impact. Verify mandatory protected regressions independently. Use [native project intelligence](../references/project-intelligence.md) for local query/freshness rules.

For Enterprise Component Lab consumers verify actual grid selection scope, hidden-field exclusion, invalid decimal precision and bounds, keyboard/focus and appearance state, callback business effects, and destruction/remount as applicable. Run package core/browser lab tests via [verification runner](../scripts/verify_package.py) when maintaining the skill; product-specific regressions remain separate.
