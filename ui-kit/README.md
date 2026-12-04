# ProductHero UI kit 1.0 — reusable static patterns

Preferred foundation for **new** application prototypes: daisyUI 5.8.3 with Tailwind 4.1.18, native HTML and vanilla JS. Existing projects retain approved libraries/tokens unless migration is explicitly approved. This is a local code library, not an AI skill. No runtime CDN or backend.

## View now

Open site/index.html directly or serve site/ on a local static server. The included original foundation CSS provides a usable fallback and three themes. The workbench displays whether compiled daisyUI loaded. The fallback is not daisyUI, and does not certify the compiled appearance.

## Compile once, reuse locally

From ui-kit/ (authorized Node/npm environment):
```bash
npm install
npm run build
npm run check
```
Direct dependencies pinned. Review and commit the generated package-lock.json for repeat builds using npm ci. The build writes site/assets/daisyui.css and build-info.js, with recorded byte count/hash. Commit actual generated files after successful build and browser checks; never hand-author output or set ready=true to fake it. v1.9.2 CI compiled CSS and produced a lockfile successfully; those build artifacts are not committed. The current candidate has new source inputs, so rebuild and validate before reuse. No committed ready build is claimed.

## Reuse

Use components.json as the canonical catalogue: copy the matching data-component markup from site/index.html, including its required behavior, into the product repository. Copy foundation.css and verified compiled daisyui.css (load compiled CSS first, then foundation; set data-library="daisyui" only when loaded). For new class variants recompile against the actual target site using src/ui.css and adjust @source path. Do not copy demonstration-specific IDs without namespacing repeated instances, and don't import the whole workbench JS blindly; wire only relevant functions and test contracts. Theme names are light, mono, dark. Theme switching must not reset state. For fallback set data-library="native"; never describe fallback as compiled library output.

The 13 patterns cover shell, themes, metrics, searchable queue, form, confirmation, feedback, maker-checker, evidence/ATR, capital call summary, reconciliation, camera health, incident review. Domain examples are synthetic and deliberately do not encode actual fund accounting, NBFC policy or surveillance inference. Adapt to approved requirements and test permissions, calculations and transitions.

### Exact markup reuse (no AI regeneration)

From ui-kit/:

```bash
python3 scripts/reuse.py list
python3 scripts/reuse.py extract PH-108
python3 scripts/reuse.py copy-workbench /path/to/new-product/site
```

Extraction returns the registered HTML block verbatim. PH-101 is the entire workbench shell including its examples; other IDs are individual markup patterns. The example behavior script is shared and tied to workbench IDs, not a generic drop-in component runtime. Wire and test only the required behavior in the new product. The copy command refuses existing directories and requires a verified local compiled CSS file/hash; for explicitly labelled non-daisyUI fallback only, add `--allow-fallback`. It copies the example, not a finished product. Do not retain unused example sections.

## Quality and efficiency

Reuse before generating; select a component ID and record any deviation. Existing design master is authoritative; map tokens to the daisyUI semantic color variables. Keep monochrome grayscale, accessible focus and text status. Never import a second competing UI library. Test actual browser, keyboard, narrow widths, all themes, reset, state changes, denied transitions and no unexpected network requests. Static structural checks cannot replace browser tests. Use smoke tests in tests/ after installing the project's approved Playwright/Chromium environment.

Compare against the same requirement fixture using current native-only starter versus UI kit: elapsed implementation time, changed lines, new bespoke CSS, input/output tokens (if measured), confirmed functional defects, accessibility findings and task completion. No savings claim until measured.

Sources: https://daisyui.com/docs/install/ ; https://daisyui.com/docs/themes/ ; https://github.com/saadeghi/daisyui/tree/v5.8.3 (MIT). Original ProductHero markup/CSS/JS; no external skill or upstream asset copy. Retain library notices when distributing compiled CSS.

## Reusable runtime starter
The original 13 examples remain intact. See [runtime and scaffold](../prototype-runtime/README.md) for scoped behavior helpers and the new starter. The CSS build now scans both workbench and runtime template, and records a source fingerprint for scaffold reuse. Rebuild after source changes. Generated CSS and lockfile remain pending.

## Original palette library
Open [palette gallery](site/palettes.html), or see [palette system](../references/palette-system.md) for ten original presets, 30 appearances, custom overrides and reproducible contrast checks. Existing workbench defaults remain unchanged. New scaffold includes the palette CSS and chooser. No external assets.

## Stabilization checks
Use [package verification](../references/package-verification.md) to compile and test. Build metadata now includes [exact input manifest](build-inputs.json), package lock and output hash. Both scaffold and workbench copy reject stale builds. Rebuild previous assets; no silent fallback on a mismatched ready marker.

## Enterprise Component Lab
Open [enterprise.html](site/enterprise.html). Five independent native patterns, [API and usage](../references/enterprise-components.md), [registry](enterprise-components.json). Use only relevant components; preserve old examples and approved product stack. The build now scans enterprise HTML and JS and records the updated source fingerprint. Run the unified package checks for real browser evidence.
