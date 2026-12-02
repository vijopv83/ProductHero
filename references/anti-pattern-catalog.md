# UI anti-pattern and design-craft catalogue

This is a review aid, not a ban list. A deliberate brand or task-specific reason may justify a pattern; explain the reason.

## Visual anti-patterns
- Generic dashboard made of identical KPI cards with no task hierarchy.
- Decorative gradients, glow, glass effects or shadows without information or interaction purpose.
- Uniform radius, spacing and typography on every surface regardless of component role.
- Too many accent colors, badges, borders or competing primary buttons.
- Emoji used as interface icons; inconsistent icon families.
- Fake charts, meaningless metrics, placeholder testimonials or fabricated trust signals.
- Vague labels such as "Click here" and "Learn more" where the action can be named precisely.
- Dense operational tables with tiny text, poor alignment or hidden actions.
- Marketing-page patterns imposed on internal workflow screens.

## Interaction and accessibility anti-patterns
- Clickable `div`/`span` without semantic role, keyboard behavior and accessible name.
- Icon-only buttons without accessible labels.
- Inputs using placeholder text as their only label.
- Focus outlines removed without a visible replacement.
- Status conveyed only through color.
- Destructive actions without confirmation or recovery where appropriate.
- Dialogs that do not manage focus and Escape behavior.
- Motion that ignores `prefers-reduced-motion` or obscures task feedback.
- Form errors that are not associated with the relevant field.

## State and content anti-patterns
- Happy path implemented while loading, empty, error, partial, conflict, offline or permission states are absent.
- Silent failures, fake success messages or optimistic updates without rollback.
- Placeholder copy, dead links, inert buttons or unimplemented menu items presented as working.
- Fake live data, fake AI detection, fake financial results or false compliance claims.
- Numeric values without currency, unit, precision, date or period context.

## Code and design-system anti-patterns
- Repeated one-off colors, spacing and radii outside token system.
- `transition: all` or indiscriminate motion on every element.
- Raw arbitrary z-index values without a layering scale.
- Page-specific CSS that duplicates shared component behavior.
- A theme switch that changes only backgrounds while breaking semantic contrast.
- A redesign that silently removes actions, content, permissions, IDs or workflow states.

## How to use this catalogue

Run static checks where deterministic detection is possible. Use reviewer judgment for context-dependent issues. Scope checks to changed files when possible so legacy issues do not drown out new regressions. Report pre-existing findings separately from findings introduced by the change.
