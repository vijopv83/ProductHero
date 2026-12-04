# Native colour palette system

For new visual identity or approved brand change only. Existing approved design has priority. Ten original presets retain the five raw swatches from the approved proposal; they are not SmartDuke extracts. Palette selects brand identity, appearance selects light/mono/dark, design direction and motion remain independent. Use existing canonical tokens first. No external assets or skills.

Source: [catalogue](../ui-kit/palettes/catalog.json); generated [CSS](../ui-kit/site/assets/palettes.css); [contrast report](../ui-kit/palettes/contrast-report.json). Read only the chosen palette's effective tokens, not all CSS as model context. Include palette stylesheet after foundation; set data-palette on the root alongside data-theme. Remove data-palette to preserve original defaults. No automatic migration. Black & White stays grayscale and retains workflow state.

## Contrast contract

44 declared opaque foreground/background pairs per appearance: base foreground, muted text and eight semantic role colours against all three base surfaces (30 text checks); corresponding eight role content colours against role fills (8 text checks); line/focus against three surfaces (6 non-text checks). Require at least 4.5:1 normal text and 3:1 meaningful boundaries/focus against intended adjacent surfaces. Use unrounded sRGB relative luminance. Stronger internal fit targets are 4.7 and 3.2 for derived foregrounds; never treat a rounded failing ratio as passing. Status uses text/icon as well as colour; links underlined where differentiation requires it; ensure focus offset has the checked surrounding surface. Arbitrary cross-role combinations, alpha, gradients, disabled/hover variants, charts, overlaid media and actual rendered component states require additional project-specific checks; don't claim complete WCAG conformance from token maths. Sources: [WCAG 2.2 text contrast](https://www.w3.org/WAI/WCAG22/Understanding/contrast-minimum.html), [non-text contrast](https://www.w3.org/WAI/WCAG22/Understanding/non-text-contrast.html).

## Custom approved brand

Use existing approved brand files. For a new brand derived from a preset, copy [custom example](../ui-kit/palettes/custom.example.json) to product workspace, choose unique custom- ID and exact six-digit hex overrides by mode. Run from skill checkout: `node ui-kit/palettes/build.cjs custom /path/to/brand.json /path/to/new-brand.css`. The compiler validates all modes before creating a new output file, rejects unknown keys, failed pairs and non-grayscale mono. It does not silently change exact custom overrides or overwrite output. Load generated custom CSS after foundation and select its custom ID. For a scaffold using custom brand add an approved option and preserve the same contract; the generic runtime selector lists the built-in palettes. If an approved existing brand fails contrast, report conflict and seek approval for a correction rather than silently overriding it.

## Verify and use

From skill root:
```bash
node ui-kit/palettes/build.cjs --check
node ui-kit/palettes/test.cjs
```
View `ui-kit/site/palettes.html` locally. The standalone gallery uses original foundation CSS, not compiled daisyUI. Built-in palette selection is available in terminal questionnaire and new scaffold. Run actual browser checks of text, controls, status, focus, narrow width, three appearances, persistence and no workflow reset; record actual evidence. Generated CSS may be reproduced with --write; do not manually edit generated tokens.
