# UI/UX specification acceptance — v1.9.4 candidate

Mapping to the user's 40 acceptance criteria. Status reflects current implementation and known evidence, not overall release approval. Existing historical CI is not proof of new candidate behavior. No criterion is marked fully verified solely from guidance. See root [validation](../../VALIDATION.md).

| ID | Criterion | Status | Relevant implementation/evidence/gap |
|---|---|---|---|
| AC-01 | Preserve skill capabilities | Implemented, verification pending | capabilities/registry.json; compare all 126 prior records and CI; full behavioral evidence pending. |
| AC-02 | Preserve domains and palettes | Implemented, verification pending | Existing 76 packs and 10 presets retained; rerun native and browser tests. |
| AC-03 | Guided design config | Implemented, verification pending | scripts/configure.py extended/save/reuse; preference unit and actual CLI checks needed. |
| AC-04 | Product-specific design system | Partially implemented | Existing design master and new contract guidance; product fixture implementation/evaluation pending. |
| AC-05 | Semantic tokens enforced | Partially implemented | Existing palette compiler and design scanner; comprehensive rendered token enforcement pending. |
| AC-06 | Reusable component standards | Partially implemented | Existing workbench/runtime/EL; full state coverage pending. |
| AC-07 | Screen archetypes | Implemented guidance, verification pending | references/ui-ux/lifecycle.md; reusable working page templates and behavior pending. |
| AC-08 | 100-point framework | Implemented, verification pending | audit-catalog.json; 100 checks; pure tests passed in isolate, native rerun pending. |
| AC-09 | Stable core IDs | Implemented, verification pending | 20 groups × 5 stable IDs; core validation. |
| AC-10 | Automated consistency checks | Partially implemented | Existing static scanner plus limited browser observations; cross-screen style comparison pending. |
| AC-11 | Responsive checks | Implemented, verification pending | ui_audit_browser.py page overflow and viewport plans; actual fixture pending CI; broader layout manual. |
| AC-12 | Automated accessibility | Partially implemented | Simple contrast, obvious name and duplicate ID candidates; axe and full tree analysis not implemented. |
| AC-13 | Manual accessibility tracked | Implemented guidance, verification pending | Atomic evidence and manual review contract; actual assistive testing pending. |
| AC-14 | Theme compatibility | Partially implemented | Existing palette suite and case steps; full product theme states pending. |
| AC-15 | Interaction states | Partially implemented | Case assertions and previous component tests; exhaustive state fixtures pending. |
| AC-16 | Critical workflows | Partially implemented | Explicit task assertions and mandatory gate; actual domain journey tests required. |
| AC-17 | Role experience | Partially implemented | Role scope/metadata and workflow gates; independent identity and full role tests pending. |
| AC-18 | Mock consistency | Partially implemented | Canonical fixture/reconciliation guidance; no generic reconciliation engine. |
| AC-19 | Imported HTML baseline | Implemented, verification pending | Existing static scanner; declared inventory and screenshot manifest; actual import exercise pending. |
| AC-20 | Unexpected feature removal | Implemented, verification pending | compareCapabilities detects missing declared IDs; pure seeded tests; actual dynamic feature inventory not automatic. |
| AC-21 | Persist visual baseline | Implemented, verification pending | New-only screenshot manifest; seeded fixture CI pending; owner approval external. |
| AC-22 | Visual regression | Partially implemented | Exact hash/context diff; pixel diff and approval visualization pending. |
| AC-23 | Authorized remediation | Partially implemented | Native engineering and lifecycle instructions; no universal automatic patch engine. |
| AC-24 | Retest corrections | Partially implemented | Persistent browser cases and retest evidence requirement; remediation fixture end-to-end pending. |
| AC-25 | Preserve approved requirements | Partially implemented | Canonical design contract and inventory; actual multi-session behavior pending. |
| AC-26 | Change impact | Partially implemented | Existing lexical index and lifecycle routing; semantic traceability pending. |
| AC-27 | Regression rerun | Implemented, verification pending | Existing runner and saved case plans; latest candidate CI pending. |
| AC-28 | Deterministic scoring | Implemented, verification pending | 20 isolate assertions; native suite pending. |
| AC-29 | Mandatory gates override score | Implemented, verification pending | 99-point critical and missing gate tests; native suite pending. |
| AC-30 | HTML quality report | Implemented, verification pending | scripts/ui-audit.cjs emits report and JSON; native CLI/report test needed. |
| AC-31 | Traceable handoff | Partially implemented | Existing handoff and JSON references; actual end-to-end handoff pending. |
| AC-32 | Simulation transparency | Implemented guidance, verification pending | Existing master and lifecycle contract; product review required. |
| AC-33 | Confidential protection | Partially implemented | Local synthetic scope, new-only files, no nonlocal HTTP; user review required, not a sandbox or DLP. |
| AC-34 | Deployment preserved | Implemented, verification pending | Existing deployment code unchanged; actual deploy requires explicit authorization. |
| AC-35 | Standalone | Implemented, verification pending | One SKILL, no new external AI skills/dependencies; structure/CI check. |
| AC-36 | Seeded defect fixture | Implemented, verification pending | Four defect classes in Chromium fixture; broader supplied seed inventory pending. |
| AC-37 | Valid fixture false positives | Implemented, verification pending | One clean fixture; broader valid variants and measured false positive rate pending. |
| AC-38 | Existing regression | Blocked pending rerun | v1.9.2 passed, v1.9.3 CI failed import/name/overflow; candidate corrections require fresh CI. |
| AC-39 | README usage | Implemented, verification pending | Actual CLI examples and linked references; verify links/CLI. |
| AC-40 | Limitations disclosed | Implemented | This matrix, validation and README; no claim all 40 complete. |
