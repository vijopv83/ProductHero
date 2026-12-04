# Design-system governance

## Design brief and modes (substantial work only)

Before a substantial new surface, maintain `design-system/brief.md` with product purpose, primary user/task, ranked design principles, brand constraints, target devices, density, success metric and out-of-scope items. For each screen, maintain a composition spec and state matrix. Route work through discover, shape, craft, redesign, critique-only, adapt, unhappy-states, polish or finalize. Critique-only must not modify source.

## Sources of truth

1. `design-system/MASTER.md` — product-wide visual language and design principles.
2. `design-system/tokens.json` — machine-readable primitive, semantic and component tokens.
3. `design-system/tokens.css` — generated CSS; never hand-edit generated output.
4. `design-system/pages/*.md` — page-specific overrides, only where justified.
5. `design-system/components.md` — reusable component contracts and state matrix.
6. `design-system/decisions.md` — approved decisions, rejected alternatives and rationale.

## Three-layer token model

- Primitive: raw palette, spacing, typography, radii, shadows and motion values.
- Semantic: purpose-based aliases such as canvas, surface, foreground, muted text, primary action, border, focus, success and danger.
- Component: button, input, table, dialog, navigation, badge and chart-specific aliases.

Components must consume semantic/component tokens, not raw hex values. Page-specific overrides should use existing tokens first. Add new tokens only when a genuine semantic role is missing.

## Theme contract

Every project prototype must provide:

- `light`
- `mono` (Black & White; neutral grayscale only)
- `dark`

The themes share the same semantic token names, components, navigation, content, state transitions and validation. Theme switching must not reset forms, selected records, filters or workflow state. Persist preference where browser storage is available, but fail safely if storage is blocked.

Black & White is not a low-contrast accessibility mode. It must use readable grayscale, visible borders/focus and non-color status cues. Status meaning must be communicated by text and/or icon as well as color.

## Visual craft and consistency

Use purposeful hierarchy, readable typography, deliberate spacing, meaningful density, consistent SVG iconography, domain-appropriate data formatting and restrained interaction. Avoid generic card grids, decorative gradients, meaningless KPIs, vague CTAs, emoji icons and color-only status. Context may justify an exception, which must be recorded. Compare all screens together for navigation, typography, spacing, table density, action labels and theme consistency.

## Component contract

Each shared component defines: anatomy, semantic purpose, variants, sizes, default/hover/focus/active/disabled/loading/error/read-only states, keyboard behavior, accessible name, responsive behavior and test IDs where useful.

## Page overrides

A page override may change layout, density or component composition only when the page has a documented need. It must not create a parallel token system. It must identify the affected components and tests. An override cannot weaken accessibility or feature-preservation rules.

## Change control

Before changing the design system:

1. Read the current master, tokens, page overrides and approved screenshots.
2. Identify all affected pages and components.
3. Explain whether the change is additive, corrective or a breaking visual change.
4. Obtain approval for brand changes, global typography changes, token renames, theme removal or broad component redesign.
5. Migrate in small batches and retain a rollback path.
6. Run design-token validation, accessibility checks, browser tests and visual comparison.
7. Update decision records and release notes.

Do not overwrite an existing `MASTER.md`, tokens file or page override merely because a generator can recreate it. Read and reconcile first.

For new projects map UI kit daisyUI semantic variables to approved tokens; do not mix competing libraries. See [UI kit](../ui-kit/README.md) and [design module](../modules/03-design.md).

For new visual identity or approved changes see [native palette system](palette-system.md). Palette and appearance are separate, exact custom overrides must pass semantic contrast checks, and approved existing tokens retain precedence. Never silently recolour existing applications.

For new prototypes the [prototype build policy](prototype-build-policy.md) requires explicit product-specific identity, rendered token assertions and comparable component groups, plus functional assertions in all three themes. Human design review and actual accessibility remain distinct. Reuse registered domain patterns before creating parallel components.
