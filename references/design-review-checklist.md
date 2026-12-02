# Design review and release checklist

## Design direction and composition
- [ ] Design brief identifies primary user, task, product purpose, ranked principles and success metric.
- [ ] Composition spec defines information hierarchy, primary action, layout, components, data and acceptance criteria.
- [ ] If visual direction was uncertain, materially different options were compared; if not, unnecessary variants were avoided.
- [ ] Design choices are justified by task/domain fit rather than trend alone.

## Product fit
- [ ] Design reflects actual user roles, tasks, domain terminology and operational context.
- [ ] Primary action and next step are obvious without verbal explanation.
- [ ] Data density matches the work: operational tables can be compact without shrinking body text.
- [ ] Empty, loading, error, no-permission, read-only and success states are designed.
- [ ] Financial values show currency, units, precision, sign, date/period and rounding context where relevant.
- [ ] Simulated data, camera feeds, AI events and role permissions are clearly labelled as demonstrations.

## Visual system
- [ ] Master design system and page overrides are documented.
- [ ] Primitive → semantic → component tokens are used consistently.
- [ ] No unexplained hard-coded colors or one-off spacing values in components.
- [ ] Typography hierarchy and tabular numeric alignment are consistent.
- [ ] Icons use one consistent SVG icon family; no emoji as UI icons.
- [ ] Charts match the data question and include labels/legends/accessible alternatives.
- [ ] Motion is purposeful, restrained and respects `prefers-reduced-motion`.

## Themes
- [ ] Light, Black & White and Dark all render correctly.
- [ ] All themes expose identical functionality and content.
- [ ] Text, controls, borders, focus rings, status indicators and charts remain legible.
- [ ] Theme switch preserves current form values, filters, selected records and workflow state.
- [ ] Theme preference persists where storage is available and degrades safely where unavailable.

## Accessibility and responsive behavior
- [ ] Semantic HTML and heading hierarchy are valid.
- [ ] All controls have visible labels or accessible names.
- [ ] Keyboard-only navigation works; focus is visible and not obscured.
- [ ] Dialogs manage focus, Escape and return focus correctly.
- [ ] Validation errors are associated with fields and preserve entered values.
- [ ] Status is not conveyed by color alone.
- [ ] Text reflows at 200% zoom and narrow widths; long identifiers and badges do not clip.
- [ ] Touch targets are at least 44×44 CSS px where practical.
- [ ] Contrast is measured against WCAG 2.2 AA targets; this is not a certification.
- [ ] Reduced-motion preference is respected.

## Craft finish pass
- [ ] Hierarchy: primary action and key information are visually dominant.
- [ ] Typography: scale, line length, tabular numerals and metadata remain readable.
- [ ] Surfaces: elevation, borders and backgrounds communicate grouping rather than decoration.
- [ ] Spacing: repeated patterns follow a consistent rhythm.
- [ ] Iconography: one coherent SVG icon system; accessible labels for icon-only actions.
- [ ] States: loading, empty, error, partial, conflict, offline, success and domain states are covered.
- [ ] Motion: purposeful, bounded and reduced-motion aware.
- [ ] Microcopy: actions, validation, errors and empty states are specific and helpful.
- [ ] Pixel honesty: no overlaps, clipping, inconsistent alignment or misleading fake content.
- [ ] Data formatting: amounts, units, precision, dates, percentages and signs are explicit.

## Browser and visual verification
- [ ] Test widths: 360/375, 768, 1024 and 1440 CSS px (add domain-relevant sizes).
- [ ] No page-level horizontal overflow; data tables may scroll inside labelled containers.
- [ ] Capture before/after screenshots at stable viewport sizes.
- [ ] Inspect all intentional visual changes; do not rely only on screenshot-diff percentages.
- [ ] No uncaught JavaScript errors, broken links, missing assets or console warnings introduced by the change.
- [ ] Existing feature and workflow tests pass in every supported theme.
- [ ] Print styles preserve essential documents and hide nonessential navigation/actions.

## Anti-generic review
- [ ] No unexplained decorative gradients/glows, identical KPI-card grids, excessive badges or uniform component styling.
- [ ] No fake metrics, testimonials, AI detections, trust claims or vague placeholder copy.
- [ ] No dead links, inert controls or actions that only change a status message while claiming to perform a business action.
- [ ] Any intentional exception to the anti-pattern catalogue has a task/brand rationale.

## Reporting
Report each item as PASS, FAIL, NOT RUN or NOT APPLICABLE with evidence. Never report a manual check as automated or an unexecuted test as passed.
