# Enterprise UI standard — v1.1

## Design philosophy

Task-first, product-aware, calm, dense but readable. Choose the visual system from the product category, industry, personas, user tasks, data density and operational risk. Do not use a trendy visual style without explaining its functional benefit. Prefer strong hierarchy, purposeful whitespace, clear states and predictable interactions. Avoid decorative gradients, excessive cards, oversized headings, arbitrary glass effects and unnecessary animations in enterprise workflows.

## Required design intelligence output

For every new project or material redesign, produce:
- `design-system/MASTER.md` — global design direction and rationale.
- `design-system/tokens.json` — primitive, semantic and component tokens.
- `design-system/tokens.css` — generated CSS.
- `design-system/components.md` — component contracts and states.
- `design-system/decisions.md` — design decisions, evidence and rejected alternatives.
- `design-system/pages/<page>.md` — only justified page-specific deviations.
- `design-system/preview.html` — preview of tokens and the three themes.

Use the optional UI UX Pro Max engine when installed. Its search results must be verified and recorded. If unavailable, use local defaults and say the external design search was not run.

## Default foundations

- Default implementation: semantic HTML5 + compiled local Tailwind CSS + vanilla JavaScript.
- System sans-serif by default; optional product-appropriate font pairing only with a performance/fallback strategy.
- Body text 14–16px; dense table metadata may be 12–13px but never compromise legibility; body line-height around 1.5.
- Page heading 24–28px; section headings 16–18px.
- Spacing scale: 4, 8, 12, 16, 24, 32, 48px.
- Radius scale: 4, 6, 8, 12px; use consistently.
- Use tabular numerals for financial and operational data.
- One clear primary action per task; secondary actions are visually subordinate; destructive actions are explicit and confirmed.
- Target 44×44px interactive controls where practical.
- Use semantic CSS variables and component tokens; no raw hex in component markup.
- Use consistent SVG icons (Lucide-style or a project-approved family); no emoji as interface icons.
- Motion must communicate state or hierarchy, remain restrained and respect `prefers-reduced-motion`.

## Three mandatory themes

- `light`: light neutral canvas, white surfaces, dark ink and a restrained brand accent.
- `mono`: white/black/gray only. It must remain fully readable and use text/icons/borders in addition to color for state.
- `dark`: dark neutral/navy canvas, differentiated surfaces and accessible foreground/accent colors.

All themes use the same semantic token names and preserve the same controls, content, navigation, validation and workflow. Theme changes cannot reset form values, filters, selections or process state. Store the preference when available and handle blocked storage safely.

## Product-aware layout patterns

| Product context | Preferred patterns | Important design considerations |
|---|---|---|
| BFSI operations | Work queues, task dashboards, maker-checker detail, evidence panel, audit timeline | Clear ownership, status, SLA, authorization simulation, masked identifiers |
| Private equity / fund administration | Fund workspace, investor register, capital call lifecycle, reconciliation workspace, closing comparison | Currency, period, effective date, rounding, investor/fund drill-down, approval trace |
| Hedge fund operations | NAV workbench, subscriptions/redemptions, positions and exposure, exception queue | Valuation date, share class, liquidity terms, fee accrual, reconciliation, precision |
| Vision AI | Command center, camera grid, incident queue, event timeline, camera/device detail | Clearly labelled simulated feeds/events, time range, severity, evidence, confidence and false-positive review |
| General SaaS | Role-based dashboard, searchable data table, guided setup, activity log | Progressive disclosure, onboarding and predictable navigation |

These are starting patterns, not mandatory templates. The user's workflow and evidence determine the final design.

## Component contracts

Every reusable component defines anatomy, semantic purpose, variants, sizes, default/hover/focus/active/disabled/loading/error/read-only states, keyboard behavior, accessible name, responsive behavior and stable test selectors where useful.

| Component | Required behavior |
|---|---|
| App shell | Desktop navigation, narrow layout, active item, page title, breadcrumbs, role/theme controls |
| Table | Search/filter, meaningful headings, right-aligned amounts, empty state, row action, contained horizontal scroll, stable IDs |
| Form | Visible label, hint, required/error states, keyboard access, preserve inputs, read-only variant |
| Button | Primary, secondary, destructive, disabled with reason, loading with explicit status |
| Status | Text plus icon; never color-only; accessible announcement |
| Dialog | Native dialog where suitable, explicit cancel/close, Escape, focus management and restoration |
| Workflow | State labels, valid transitions, next action, exceptions and audit timeline |
| Dashboard | Meaningful KPI labels, units, time window and drill-down |
| Feedback | Inline errors, empty/loading/no-permission/failure/success states and recovery action |
| Navigation | Stable labels, current section, consistent back behavior and no dead links |
| Walkthrough | Role/scenario switching, reset, step-by-step explanation; mock data clearly labelled |
| Chart | Chart selected for a defined analytical question, labels/legend, accessible data alternative |

## UX and accessibility priorities

Prioritize in this order: accessibility; touch/keyboard interaction; performance; style consistency; responsive layout/reflow; typography and color; motion; forms and feedback; navigation; charts and data. Target WCAG 2.2 AA, including 4.5:1 normal-text contrast, 3:1 large-text and relevant UI contrast, visible focus, labels, status feedback and keyboard access. These are targets, not certification.

Avoid hover-only actions, placeholder-only labels, color-only statuses, icon-only buttons without accessible names, clipped badges/identifiers, hidden focus, unannounced loading, irreversible actions without confirmation and charts that require color alone to understand.

## Domain profiles

- BFSI: work queues, maker-checker, forms, evidence, audit trails, SLA and status; mask sensitive identifiers.
- PE/Hedge: financial tables, period/currency precision, reconciliation, effective dates, fund/investor drill-down, visible rounding and fee assumptions.
- Vision AI: video placeholders, camera grid, incident timeline, severity, time range, evidence and operational metrics; distinguish simulated feeds/detections from actual model output.

## Responsive and visual verification

Test at 360/375, 768, 1024 and 1440 CSS px; add relevant breakpoints for the product. No page-level horizontal overflow; tables may scroll inside labelled containers. Check 200% zoom, keyboard navigation, focus visibility, long text, chips, badges and numeric fields. Capture screenshots at stable viewports and all themes; compare to the approved baseline and inspect intentional differences manually. Print uses monochrome, hides navigation and nonessential controls, and preserves document content.

## Technology and licensing

Compile Tailwind locally and pin dependencies. Use relative paths for GitHub Pages. No runtime CDN. Do not redistribute paid Tailwind Plus markup. UI UX Pro Max is an optional MIT-licensed upstream project; this package does not vendor its code or datasets. Follow `references/ui-ux-pro-max-integration.md` for optional integration and attribution.
