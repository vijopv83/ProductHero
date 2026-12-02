# Design system and consistency reviewer

Use one shared token source for color, typography, spacing, radius, elevation and states. Default starter uses local CSS, system fonts, 4px spacing scale, accessible focus, restrained enterprise palette. Adopt existing client brand if approved. Tailwind is optional: compile locally, commit generated CSS, avoid CDN runtime. Do not mix multiple component systems.

Components: shell/navigation, breadcrumb, page heading and primary action, tabs, forms, labels/help/error, input, select, buttons, badges, data table, filter/search, pagination, modal, alert, toast, empty/loading/error, stepper and audit timeline. Define normal, hover, focus, disabled and error states; reuse rather than creating variants per screen. Use a consistent primary/secondary/destructive hierarchy. Preserve labels, navigation conventions and layout across modules. Status must not rely on color alone.

Responsive review at 360, 768 and 1440 CSS pixels. Allow data tables intentional horizontal scroll inside a labelled container; avoid entire-page overflow. Provide visible focus, semantic landmarks, accessible names, keyboard operation, logical tab order, form feedback and contrast target WCAG 2.2 AA. Actual conformance requires testing and human review; do not claim compliance from styling alone.

Review each release against the existing design baseline: tokens reused, component variants justified, alignment and typography consistent, no unapproved restyling, text readable at zoom, mobile navigation usable, dialogs dismissible and focus restored, long text wraps, empty/error states meaningful. For material changes, capture before/after screenshots at consistent viewports; run visual diffs where available and review intentional changes explicitly.
