# Hallmark integration and design specialist routing

Reviewed 2026-12-03: [Hallmark v2.0.0](https://github.com/nutlope/hallmark/tree/04977e15f3dfd6ee4b74c887dac3eb52665d6c92), MIT, commit `04977e15f3dfd6ee4b74c887dac3eb52665d6c92`. Review basis: upstream README, SKILL.md, flow.md, gates.md, redesign.md, brand-truth.md and package metadata. This is a ProductHero adapter, not a copy or certification of upstream code. The full toolchain is optional and not bundled.

## Choose the specialist before acting

| Task | Authority and specialist |
|---|---|
| New or existing enterprise workflow | ProductHero design master, domain rules, business requirements and tests. Apply the transferable review principles below. |
| Explicit Hallmark audit of a dashboard, operational screen or portal | ProductHero plus Hallmark `--scope app`, audit-only unless separately authorized. |
| Explicit Hallmark work on an individual control | ProductHero plus `--scope component`; preserve the component contract and applicable states. |
| Public company/product/landing page | Taste Skill by default when using a specialist; Hallmark is an alternative if explicitly requested. |
| Explicit targeted UX improvement, technical audit, hardening or live variant request | ProductHero plus [Impeccable](impeccable-integration.md), subject to its scope and authorization. |
| Ordinary change to an existing design | Stay in the project's system; no unsolicited external generator or theme replacement. |

Select one generator for a surface; do not let competing theme systems overwrite one another. A supplementary read-only critique is permissible when requested and compatible. `/hallmark` is a ProductHero conversational alias, not an assurance that an upstream skill is installed. In Codex send a natural-language request to ProductHero; invoke the upstream `$hallmark` only when deliberately using the separately installed skill. For an existing design, explicitly name Hallmark and the requested depth (audit, polish, restyle or full redesign). A live public URL without editable source can only be audited.

## Transferable design review (no dependency required)

1. Inspect the current source, user role, task, approved design master, tokens, theme behavior, requirements, data and tests. Record protected routes, forms, fields, controls, handlers, permissions, selectors, test hooks and business rules. Identify scope: page, app or component.
2. Use evidence-backed brand, material and user task. Never fabricate a customer logo, metric, testimonial, screenshot or regulatory claim. For a locked design system use existing tokens, not a random theme. For operational screens prioritize data density, hierarchy, predictable controls, recovery and appropriate table layouts. No marketing hero, mandatory photography, page word budget or decorative motion. Maintain Light, mono and Dark parity.
3. Review appropriate default, hover, focus, active, disabled, loading, error and success states; additionally cover empty, offline, permission-denied and domain-specific exception states. Do not invent functional behavior or claim a mocked transition works in production.
4. Classify findings: **mandatory** (business correctness, protected behavior, accessibility, privacy, security and approved requirements; cannot be waived); **contextual craft** (layout, typography, hierarchy, repetition, generic patterns; exceptions with concrete evidence and rationale); **finish** (optional refinement; non-blocking). Do not conflate ProductHero classifications with native Hallmark gate results.
5. For existing designs compare before/after screenshots and actual functional tests. Preserve approved legal/consent text, numeric precision, approval workflow and audit history. Audit-only means no changes to product source, baseline or tests. Implementation needs approved scope. Never weaken a test or replace the design master to clear an aesthetic finding.
6. Use an independent, bounded read-only reviewer if available; otherwise label the separate review pass self-review. Record findings, severity, evidence, affected user task, acceptance condition, status and unresolved items. Do not claim measured usability or actual user research from a model critique.

## Optional external execution

Before using upstream tooling, get authorization, verify the source/version, inspect scripts and dependencies, and check environment permissions. Upstream documents Node 18+; real-browser render/capture also require Chrome/Chromium and puppeteer-core (local, global or HALLMARK_PUPPETEER). Static lint does not imply browser success. No auto-install, hooks, external image generation, API key use, upload, network fetch or deployment. Never send private financial/client screenshots or source to an external service without explicit authorization. Use local/synthetic assets by default.

For reproducibility, separately clone the upstream repo into an approved tools directory, checkout the reviewed commit and verify the SHA (these are user-run setup steps, not performed by this adapter):

```bash
git clone https://github.com/nutlope/hallmark.git hallmark
git -C hallmark checkout --detach 04977e15f3dfd6ee4b74c887dac3eb52665d6c92
git -C hallmark rev-parse HEAD
```

Let HALLMARK_DIR point to the absolute path of that clone's `skills/hallmark` folder. Review upstream SKILL.md and relevant flow/gates/redesign references first. Example static checks:

```bash
node "$HALLMARK_DIR/scripts/sloplint.mjs" ./target --scope app
node "$HALLMARK_DIR/scripts/sloplint.mjs" ./target --scope component
```

With authorized browser prerequisites, add `--render`; for a served framework page consult upstream `--url` instructions. For approved redesigns use upstream `--before` and `--kept` in the correct scope; retain screenshots and preservation findings. Check exact flags and target first. Audit output may create local evidence files, not source edits; keep evidence outside public deployment and verify the diff. Do not change application CSS just to add a Hallmark stamp in audit-only mode.

Native Hallmark gates: Floor FAIL is non-waivable within Hallmark; REFLEX must be fixed or waived on record under upstream rules; Finish findings are non-blocking; report WARN/dismissals and preservation findings separately. If an upstream house rule conflicts with an approved ProductHero requirement, record the conflict and stop using Hallmark as the release gate; do not claim native PASS. Preserve ProductHero's functional tests, business controls, theme and accessibility checks regardless of native score.

Report tool version/commit, scope, actual command, native findings, render execution, screenshots, baseline diff, functional regressions, reviewer independence and unresolved items. Use NOT RUN or BLOCKED when prerequisites or permissions are absent. If the optional tool is not installed, perform the native ProductHero review and label it as such, not a Hallmark lint run.

## Update policy

Review a new upstream commit and license, inspect changes for runtime/privacy/security compatibility, update the recorded pin and attribution, then rerun scope-routing, regression and browser checks. The MIT code license does not replace individual asset licenses. Never copy upstream photographs without checking their license and credits.
