# Advanced native UI/UX verification (v1.9.5)

Extend the existing local browser capture, not a new skill. Use only approved synthetic data and a reviewed local HTTP origin. Ordinary library Pillow is optional for pixel reporting, separately pinned in requirements-ui-audit.txt; no external AI skill. Core/legacy starter requirements remain unchanged. See [Playwright CDP](https://playwright.dev/python/docs/api/class-cdpsession), [Pillow ImageChops](https://pillow.readthedocs.io/en/stable/reference/ImageChops.html) and [execution](execution.md).

## Execute
```bash
python3 -m pip install -r starter/requirements-dev.txt -r requirements-ui-audit.txt
python3 -m playwright install chromium
python3 scripts/ui_audit_browser.py /path/to/plan.json /path/to/new-evidence
python3 scripts/ui_visual_diff.py /path/to/before/visual-manifest.json /path/to/after/visual-manifest.json /path/to/new-diff
node scripts/ui-audit.cjs score /path/to/current-record.json /path/to/new-result.json /path/to/new-report.html /path/to/previous-record.json
```

New evidence directory only. Existing hash-only compare and score without prior argument continue working. Pixel comparison checks exact screenshot bytes against each manifest, safe relative PNG basenames, nonempty matching cases/context, dimensions and bounded image size. Output exact changed-pixel count/ratio, bounding box, before/after/difference PNGs and separate HTML review. No automatic baseline update, perceptual threshold or change approval. Context change, missing/added case or dimensions require review, not equality. Use same browser/OS/font, viewport, fixture, theme, role, state, data and steps. Protect private evidence.

## Explicit browser cases
Existing click, fill, select, expect_text, expect_visible, expect_value retained. Additional actions: press (value Playwright key), expect_hidden, expect_disabled, expect_focus, expect_count (integer value), expect_sum (selector matches row elements, total is unique total selector, attribute is data-* containing exact signed integer minor units). No floating conversion or invented accounting rule; approve currency/scale, inclusion, rounding and total semantics. Verify actual displayed values too; a correct hidden attribute alone does not prove financial UI. Role switching is synthetic. Assert both permitted and denied actions and resulting business state, not visibility alone.

Optional case fields:
```json
{
 "id": "review-light",
 "url": "http://127.0.0.1:8000/index.html",
 "width": 360,
 "height": 800,
 "context": "approved synthetic role/state/fixture/density/theme",
 "ax_tree": true,
 "steps": [
  {"action":"expect_hidden","selector":"#approve"},
  {"action":"click","selector":"#switch-role"},
  {"action":"expect_visible","selector":"#approve"},
  {"action":"press","selector":"#approve","value":"Enter"},
  {"action":"expect_focus","selector":"#approve"},
  {"action":"expect_text","selector":"#status","value":"Approved"},
  {"action":"expect_sum","selector":".amount","total":"#total","attribute":"data-minor"}
 ],
 "style_groups":[{"id":"primary-action","context":"light/normal/compact","selector":"#save","properties":["fontSize","fontWeight","lineHeight","padding","borderRadius"]}],
 "repeat":{"cycles":3,"steps":[{"action":"click","selector":"#toggle"},{"action":"click","selector":"#toggle"}],"max_cycle_ms":1000,"max_heap_growth_bytes":5000000}
}
```

Plan schema 1, actual revision and cases array. Style comparisons use explicitly selected visible elements with matching group ID, comparable declared context and property order across cases. Record intended variants in separate groups; missing/truncated/single-case groups require review. Different signatures are candidates, not automatic defect. Only nine supported computed properties. Include at least two equivalent screen cases. The AX-tree check uses Chromium's exposed controls and missing name candidates; keyboard press/focus assertions complement existing contrast/name/overflow candidates. Not axe-core, complete WCAG or screen reader testing. Manual focus visibility, target-size exceptions, text alternatives, keyboard order, assistive technology, complex contrast and all applicable criteria remain necessary. Failed expectation is FAILED; action/environment failure BLOCKED pending diagnosis. Never classify a failed fixture as an application defect without evidence.

Repeat runs 2–20 cycles, max 200 actions, explicit state assertions and optional budgets. Uses elapsed automation time and Chromium Runtime.getHeapUsage before/after (no forced GC); navigation duration is recorded by existing scan. No claim of INP, LCP, CLS, production speed or leak-free operation. The repeat scenario must return to expected state; actual timings include automation. Use longer controlled profiling and field data separately.

## Evidence and historical report
Score command optionally accepts previous raw record. Both are scored afresh. Only same application, scope, profile and atomic instance mapping including exclusions yield deltas; verify environment and scope truth independently. Screen heatmap counts atomic evaluated/applicable and shows FAIL/PARTIAL/PENDING/PASS or UNMAPPED/NA by category, not independent screen score or hidden missing coverage. Keep reports separate and private. Historical comparison is one previous/current pair, not a persistent analytics server.

## Self-tests
Native audit CLI tests exercise new-only outputs, escaping, heatmap, historical report, blocked readiness. Advanced browser fixture includes clean and seeded low contrast, missing names (DOM and AX), missing anchor, duplicate ID, overflow, clipped control, typography discrepancy, role visibility and wrong integer total. Explicitly correct a synthetic file, rerun same scope, compare pixel images, and reject tampered screenshot. This is controlled fixture remediation, not generic autonomous app patching. New tests must actually execute in CI before verification claims. All 100 core checks and 13 mandatory gates remain unchanged; candidate observations do not automatically set core PASS. Full behavioral capability evaluations require separately executed agent/product fixtures and independent approval.
