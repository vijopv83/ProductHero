# Audit record and executable tools

Use only authorized synthetic project workspace. CLI reads explicit JSON; output creation is new-only. No dependency on another AI skill. Actual scope and evidence remain user/reviewer responsibility.

## Atomic results

`node scripts/ui-audit.cjs template new-audit.json` creates a 100-check record with placeholders; replace each placeholder instance with real approved scopes, multiple instances where required. Required metadata schema=1, application, revision, date, profile, scope. Plan array items {check,instance,screen?,component?,role?,workflow?,viewport?,theme?,state?,density?}; stable instance IDs per core check. Results array keyed by check/instance. Example:
```json
{"check":"UX-03-03","instance":"return-form/reviewer/light/1440","status":"FAIL","method":"Playwright task assertion","actual":"No reason error displayed","evidence":"evidence/run-001.json#case-7","severity":"high"}
```
Missing result defaults NOT TESTED. Supported statuses PASS, PARTIAL, FAIL, NOT TESTED, BLOCKED, INCONCLUSIVE, REVIEW REQUIRED, APPROVED NA. Conclusive records require method, actual, evidence; FAIL/PARTIAL require severity; PARTIAL cannot be high/critical. APPROVED NA requires reason, approvedBy, approvalRef. Evidence references not authenticated by code. Do not set PASS from a candidate observation or claim actual human review.

Gate records {id,status,actual,evidence}; PASS/FAIL require actual/evidence. All 13 catalogue gates required; missing is NOT TESTED. Finding minimum fields {id,check,title,severity,status,evidence,expected,actual}; resolved requires retestEvidence; high defaults blocker, critical always blocker. Record the full [finding template](../../templates/ui-ux/finding.json) in project evidence, including business/user impact and provenance; engine validates minimum gating fields, not all optional metadata. No false root cause. Report includes score, core and atomic coverage, mapped dimension counts/unmapped, category scorecard, gate status and finding/retest list. Not yet a full historical screenshot/heatmap dashboard.

`node scripts/ui-audit.cjs score audit.json new-results.json new-report.html`: 0 eligible for review; 1 not ready (report still written); 2 invalid input/I/O. All new output paths distinct and non-existing. Score may be null if all excluded. Scope completeness and approvals require reviewer validation; tool is not a release certificate.

## Browser plan

Install existing approved browser prerequisites from starter/requirements-dev.txt and Chromium. Serve only synthetic reviewed product assets at a local HTTP origin. [Plan example](../../templates/ui-ux/browser-plan.json). Each case has safe unique id, url, width/height, context describing actual role/theme/state/dataset/density and optional steps with CSS/Playwright selector: click, fill, select, expect_text, expect_visible, expect_value. For fill/select/expect_text/expect_value include value. Use explicit assertions and approved synthetic controls; no arbitrary script from config. Isolated Chromium context per case, reduced motion, fonts ready, screenshots disable animations. No automatic exhaustive route crawler. Local HTTP only, nonlocal and non-read HTTP intercepted; not security isolation for untrusted code. Private screenshots may contain data, review before sharing. Output observations and screenshot hash manifest; status OBSERVED means case executed, not all checks pass. Candidate issues need manual confirmation. 0 no recorded issues, 1 issues/blocked cases, 2 invalid/unavailable. No inference of full accessibility or functional coverage. Screenshot comparison uses context + exact hash; no approved baseline mutation, no automatic pixel localization.

## Prototype preservation

Inventories schema=1, revision, capabilities array of {id,contract} (nonempty baseline). Record actual feature IDs and detailed expected behavior, linked tests, screen/workflow/role/fields/storage as needed. [Example](../../templates/ui-ux/capabilities.json). Compare using preserve BEFORE AFTER optional decisions array. Each changed/removed approved decision {id,previousContract,currentContract,disposition,reason,approvedBy,approvalRef}; currentContract null only for approved removal. Unchanged contract still requires actual protected regression, not feature equivalence claim. Verify approved decisions outside tool. Visual diff requires nonempty unique manifest cases with same id/context and SHA256; added/missing/context changed/hash changed require review. Keep actual screenshot files, metadata and approval records. Output report/private JSON can be consumed by an independent tester but no tool call is made.

## Verification

```bash
node scripts/ui-audit.test.cjs
python3 scripts/verify_package.py --mode all --build-ui
```
The seeded Chromium fixture tests simple contrast, missing name, missing anchor and horizontal overflow versus a clean fixture. Existing package regression remains mandatory. Full 40-criterion acceptance is tracked separately; manual visual consistency, complete accessibility, critical business workflow, role and mock reconciliation, performance and visual pixel localization are not automatically solved by this first version.

For advanced local assertions, AX-tree observations, cross-screen styles, exact pixel comparison, repeated interactions and comparable historical reports see [advanced verification](advanced-verification.md). The original interfaces remain supported.
