# Standalone HTML delivery engine

Use this optional build path only for an approved single-page static product prototype. Keep the real modular workspace authoritative. This engine adds no external AI skill or runtime CDN.

## Build and verify

Install the pinned development dependencies once in ProductHero's ui-kit (review lockfile; npm ci when present). New product HTML must link one local compiled CSS path (default assets/daisyui.css) and use semantic theme tokens from the approved foundation. Set data-library="daisyui" in the modular entry after actual compilation; do not fake readiness. The target-specific build recompiles Tailwind 4.1.18 and daisyUI 5.8.3 against the reviewed site rather than copying the demo's CSS. The engine requires a new output directory outside source and leaves original source unchanged.

```bash
cd /path/to/ProductHero/ui-kit
npm install
cd ..
python scripts/standalone_delivery.py /path/to/product/site /path/to/new-dist --version 1.0.0 --licenses /path/to/asset-approvals.json
python scripts/verify_standalone.py /path/to/new-dist /path/to/reviewed-parity-plan.json /path/to/new-dist/verification-report.json
```

License manifest example (owner confirms actual rights; no inferred license):
```json
{"assets/logo.svg":{"license":"Original artwork, approved for redistribution","redistribute":true},"assets/type.woff2":{"license":"OFL-1.1; include required notice","redistribute":true,"notice":"Full required license and attribution text"}}
```
Supply actual required notices in each record; for reviewed existing data URIs use the explicit @embedded entry. The compiler's own data URI assets retain the library notices. Inline original markup/JS/assets must be approved too. Do not include real client/customer data, secrets or proprietary assets without permission.

Output: standalone.html (embedded CSS/classic scripts/media/data and version metadata), modular/ (reviewed referenced source snapshot + freshly compiled CSS), LICENSES.txt, build-report.json (hashes, raw/gzip bytes, dependencies, BUILT_NOT_VERIFIED). Actual browser evidence is separate. The compiler minifies CSS; HTML whitespace and JavaScript semantics are deliberately preserved rather than unsafe blanket minification. No gzip runtime requirement.

Use a reviewed JSON parity plan: cases array with unique id, optional viewport, steps (the explicit actions in ui_audit_advanced.run_steps plus download with selector and optional contains, expect_style with property/value, and expect_image for decoded visible media), and observe (selectors for normalized text/value/state/computed-style comparisons). Each case needs interactions, explicit expected assertions and observations. Compare exact observed final styles after bounded finite-transition settlement; infinite motion still needs a dedicated test. Compare actual HTTP modular and offline file behavior in fresh Chromium contexts with network blocking, browser/CSP errors and downloads. Include role transitions, exception paths, reset, themes, responsive and keyboard checks, asset rendering and business assertions for the actual product. Do not include unstable timestamps in parity observations unless normalized. The built-in CI fixture tests the synthetic starter; it is not actual product acceptance. Optional one-click reset on the scaffold resets synthetic scenario data/history only; existing confirmation remains. Never inject a generic storage wipe into an existing app.

## Supported scope and limits

Single index.html; local stylesheets in declared order (no @import); classic scripts including ordinary deferred external scripts moved to body end, inert inline JSON and approved relative media/font files via data URIs. Reject module/async scripts, mixed executable inline/deferred ordering, external links, multipage navigation, nested frames, srcset, unsupported SVG, unapproved assets, network API patterns and path traversal. Dynamic resource loaders, arbitrary JS dependency analysis, module semantics, SVG animations, cross-browser file storage, secret detection and full production security are not supported guarantees. CSP blocks network connectivity and common external resources; browser routing verifies exercised paths only. If unsupported, keep modular delivery or redesign with owner approval. No silent fallback to original CSS. Do not claim verification from static build alone.

## Pages-ready package

Append --pages --confirm-public-synthetic only after explicit owner approval of synthetic public content. Creates pages.zip with standalone index.html, .nojekyll and notices. Inspect contents, verify parity, then separately authorize actual deployment. No automatic publication, Git writes or secrets. Users can extract into an approved Pages source or upload via their own reviewed workflow. Never deploy a private prototype by default.

For new product acceptance use the [strict build policy](prototype-build-policy.md). The standalone builder and original parity verifier remain low-level tools for legacy and diagnostic fixtures; a build report alone does not satisfy new-prototype acceptance.
