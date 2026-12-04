# UI/UX specification acceptance — v1.9.5 candidate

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
| AC-10 | Automated consistency checks | Partially implemented | Explicit cross-screen computed style groups added; actual CI and full component coverage pending. |
| AC-11 | Responsive checks | Implemented, new verification pending | v1.9.4 seeded overflow test passed; expanded clipped control/browser fixture pending. |
| AC-12 | Automated accessibility | Partially implemented | Simple contrast/name candidates plus opt-in Chromium AX-tree and explicit keyboard/focus; no full axe or WCAG. |
| AC-13 | Manual accessibility tracked | Implemented guidance, verification pending | Atomic evidence and manual review contract; actual assistive testing pending. |
| AC-14 | Theme compatibility | Partially implemented | v1.9.4 palette/enterprise browser passed; all product states/themes still require coverage. |
| AC-15 | Interaction states | Partially implemented | Explicit keyboard/focus, visible/hidden/disabled/count assertions; broader state fixtures pending. |
| AC-16 | Critical workflows | Partially implemented | Explicit state assertions and synthetic positive/negative workflow fixture; actual product journeys pending. |
| AC-17 | Role experience | Partially implemented | Synthetic role switch and denied control tests; contextual identity and production authorization not provided. |
| AC-18 | Mock consistency | Partially implemented | Exact signed integer DOM attribute reconciliation assertion; correct inclusion/display/domain rules and actual product data tests needed. |
| AC-19 | Imported HTML baseline | Implemented, verification pending | Existing static scanner; declared inventory and screenshot manifest; actual import exercise pending. |
| AC-20 | Unexpected feature removal | Implemented, verification pending | compareCapabilities detects missing declared IDs; pure seeded tests; actual dynamic feature inventory not automatic. |
| AC-21 | Persist visual baseline | Implemented, prior verified | v1.9.4 browser fixture captured manifest; expanded before/after CI pending. |
| AC-22 | Visual regression | Implemented, new verification pending | Hash-verified pixel comparison, bounds, images and HTML; exact context required, no perceptual approval. |
| AC-23 | Authorized remediation | Partially implemented | Guided scoped remediation and actual synthetic before/after test authored; generic safe patch automation and broader tests pending. |
| AC-24 | Retest corrections | Implemented, new verification pending | Same synthetic fixture corrected and recaptured; assert findings disappear and visual evidence remains; actual CI pending. |
| AC-25 | Preserve approved requirements | Partially implemented | Canonical design contract and inventory; actual multi-session behavior pending. |
| AC-26 | Change impact | Partially implemented | Existing lexical index and lifecycle routing; semantic traceability pending. |
| AC-27 | Regression rerun | Implemented, verification pending | Existing runner and saved case plans; latest candidate CI pending. |
| AC-28 | Deterministic scoring | Implemented, prior verified | v1.9.4 native scoring assertions passed; 24 updated assertions passed JS isolate; new native CI pending. |
| AC-29 | Mandatory gates override score | Implemented, prior verified | v1.9.4 native gate test passed; new CI pending. |
| AC-30 | HTML quality report | Implemented, new verification pending | HTML and JSON score report plus heatmap/history; native CLI report tests authored. |
| AC-31 | Traceable handoff | Partially implemented | Existing handoff and JSON references; actual end-to-end handoff pending. |
| AC-32 | Simulation transparency | Implemented guidance, verification pending | Existing master and lifecycle contract; product review required. |
| AC-33 | Confidential protection | Partially implemented | Local synthetic scope, new-only files, no nonlocal HTTP; user review required, not a sandbox or DLP. |
| AC-34 | Deployment preserved | Implemented, verification pending | Existing deployment code unchanged; actual deploy requires explicit authorization. |
| AC-35 | Standalone | Implemented, verification pending | One SKILL, no new external AI skills/dependencies; structure/CI check. |
| AC-36 | Seeded defect fixture | Implemented, new verification pending | v1.9.4 four seed classes passed; expanded fixture adds AX/duplicate/clipped/style/role/reconciliation and visual tamper cases; new CI pending. |
| AC-37 | Valid fixture false positives | Partially implemented | v1.9.4 clean fixture passed; new clean/corrected comparison pending; broad false-positive measurement still needed. |
| AC-38 | Existing regression | Implemented, prior verified | v1.9.4 core/browser CI success; new v1.9.5 CI pending; legacy starter separate. |
| AC-39 | README usage | Implemented, new verification pending | README commands and advanced guide; native CLI/browser checks pending. |
| AC-40 | Limitations disclosed | Implemented | This matrix, validation and README; no claim all 40 complete. |
