# Mandatory prototype build policy

New static HTML prototypes MUST use locally compiled daisyUI, Tailwind CSS, semantic HTML and vanilla JavaScript unless the owner explicitly approves an alternative stack. Existing approved applications retain their stack. An unavailable compiler is a blocker, not implicit permission for fallback. A temporary original-CSS diagnostic scaffold is not a compliant delivery. Record alternate stack, approval reference, reason and separate verification; never label it daisyUI. No runtime CDN.

## Native acceptance gate

For supported single-page local static prototypes, prepare an explicit parity plan with a `policy` object, as in [Aurelia](../examples/aurelia-studio/prototype-policy.json). Install pinned UI kit dependencies and browser prerequisites as described in [standalone delivery](standalone-delivery.md). Run from the skill root:

```bash
python scripts/prototype_policy.py /path/to/site /path/to/new-dist /path/to/policy-plan.json --version 1.0.0
```

The gate freshly compiles against the target, packages standalone and modular snapshots, verifies source and asset hashes, and exercises each selected workflow independently in light, dark and mono in both HTTP and offline file lanes. Provide actual theme control and explicit state-preserving theme-switch assertions. No hidden waiver. A failure or unavailable prerequisite blocks acceptance. Retain build-report.json and verification-report.json; output directories must be new. Recompile and retest after edits. Legacy low-level utilities remain supported; they alone are not new-prototype acceptance.

## Class coverage and visual identity

Declare actual daisyUI classes (must appear in the compiled stylesheet), finite dynamic class candidates and any nonstyling hooks with justification. The browser inspects parsed CSS selectors and actual DOM class tokens initially and after each executed step, including hidden elements. Missing selectors or unreadable stylesheets fail. A custom CSS class is legitimate if defined in loaded CSS. This does not prove selector applicability, specificity, arbitrary runtime-generated classes or unvisited screens. For arbitrary dynamic classes enumerate approved candidates or block unsupported coverage; do not hide styling errors as hooks.

Record product, audience, direction, rationale, design reference, approval status and semantic token values. Supply expected rendered body canvas/ink/font for all three appearances. Review accent, typography, brand, assets and design artifacts with actual screens separately; this is a narrow identity check, not aesthetic scoring. Compare explicitly equivalent component variants in at least two named cases using selected computed properties. Declare intentional variants separately; no broad tolerance or auto waiver. Theme checks compare semantic state across identical actions and actual assertions, not identical colors across themes. Compare like viewports and contexts for component samples. Use the advanced UI audit and rendered accessibility checks for broader coverage.

## Reuse domain components

See [domain component templates](../templates/domain-components/README.md), original PH-101–113 registry and EL-101–105 enterprise lab. Reuse approved component APIs/markup, wire approved domain behavior and test actual data. A template is not a validated accounting, audit or AI engine.

For multi-page or other unsupported standalone packaging, report the boundary and seek explicit owner decision on modular-only/alternate delivery. Preserve existing stack. Do not present unexecuted parity as a pass.
