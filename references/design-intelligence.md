# Product-aware design intelligence

## Objective

Select a visual and interaction system that fits the product's domain, users, work patterns, data, risk and delivery constraints. Design intelligence is a decision process, not a list of fashionable styles.

## Inputs to understand

1. Product category and domain(s).
2. Buyer, approver, operator and end-user personas.
3. Top 3–5 tasks and their frequency/criticality.
4. Application type: workflow app, work queue, financial workstation, analytics dashboard, command center, investor portal, setup wizard or marketing page.
5. Data density: low, medium or high; explain the reason.
6. Data type: financial, tabular, time-series, geospatial, video/event, document/evidence or mixed.
7. Error impact and auditability needs.
8. Devices, viewport range, touch/keyboard usage and environment.
9. Brand assets, preferred palette, typography and prohibited styles.
10. Required themes, localization and accessibility target.

Ask only questions that can materially change the design. If nonessential inputs are unknown, state a reasonable provisional assumption and keep it easy to change.

## Design selection workflow

### 1. Map task to pattern

| User task | Candidate pattern |
|---|---|
| Process many pending items | Work queue with filters, ownership and SLA |
| Complete a controlled multi-step task | Wizard or stepper with save/review/confirm |
| Compare financial records | Dense table, reconciliation view and detail drawer |
| Review a single case | Split view: summary, evidence, decision and history |
| Monitor system health/events | Command center with live status, filters and event timeline |
| Explore portfolio/fund metrics | Financial dashboard with period, currency and drill-down |
| Configure a complex product | Progressive setup flow with preview and validation |
| Explain a product to a prospect | Narrative walkthrough with guided scenarios and clear outcomes |

Treat these as starting patterns. Validate against the actual workflow and screen inventory.

### 2. Choose visual style

Score candidate styles against:
- Task fit (25%)
- Information clarity and hierarchy (20%)
- Accessibility and legibility (20%)
- Consistency and maintainability (15%)
- Responsive behavior (10%)
- Performance and operational cost (10%)

This is a heuristic decision aid, not a scientific metric. Record the rationale and rejected alternatives. If a user supplies a brand/design system, respect it unless asked to critique it.

### 3. Choose density, motion and variance

Use a consistent 1–10 scale:
- Density: 1 = spacious, 10 = highly compact. Keep body text readable; increase density through layout and information hierarchy, not tiny text.
- Motion: 1 = minimal, 10 = expressive. Enterprise workflows normally use low motion; motion must clarify state and respect reduced-motion settings.
- Visual variance: 1 = conservative, 10 = experimental. Regulated and operational systems usually need restrained variance; marketing or consumer experiences may justify more.

Record each value and why it fits. Do not blindly copy upstream example values.

### 4. Choose palette and typography

- Reuse existing brand tokens when available.
- If no brand exists, choose semantic colors based on product context and contrast, not color psychology alone.
- Keep Light, Black & White and Dark themes mapped to the same semantic roles.
- Black & White uses grayscale only; status remains understandable through text, icon, shape and label.
- Use system fonts by default for offline/static prototypes. External font downloads require approval and a fallback.
- Use tabular numerals for money, percentages, IDs, dates and metrics.

### 5. Choose charts and visualizations

Start with the question, not the chart:
- Trend over time → line/area only when time continuity matters.
- Compare categories → bar/column.
- Composition → stacked bar or part-to-whole chart only when totals and parts are meaningful.
- Distribution → histogram/box plot where data volume and question support it.
- Reconciliation → table with variance and drill-down, not a decorative chart.
- Camera/events → timeline, grid or event list; never fabricate live analytics.

Every chart needs a title, unit, period, legend where relevant, source/definition and accessible textual/table alternative.

### 6. Define anti-patterns

Examples to test for—not universal prohibitions:
- Banking/regulated operations: avoid low-contrast gray, decorative gradients, color-only statuses, novelty animation and hidden approval context.
- PE/hedge operations: avoid unlabelled numbers, mixed currency precision, unexplained rounding, hidden effective dates and charts that replace reconciliation detail.
- Vision AI: avoid implying a simulated feed is live, hiding event confidence/uncertainty, treating detections as facts without review, or using a dark-only design without theme parity.
- General SaaS: avoid dashboard overload, excessive cards, unclear primary actions and empty states without recovery paths.

## Native direction selection

Use [native design directions](design-directions-catalog.md) and the [native design studio](native-design.md). Select by actual task, domain, evidence and approved brand. No external search engine or skill is required. For new prototypes choose ProductHero UI kit patterns after deciding task fit; daisyUI is an implementation foundation, not a substitute for UX. Preserve existing approved libraries.

## Persistent outputs (substantial designs only)

Create or reconcile:
- `design-system/MASTER.md`
- `design-system/tokens.json`
- generated `design-system/tokens.css` (or the project's agreed output path)
- `design-system/components.md`
- `design-system/decisions.md`
- `design-system/pages/<page>.md` only for justified overrides
- `design-system/preview.html`
- a design review report with PASS/FAIL/NOT RUN evidence

For the static starter, the published preview is `site/design-system-preview.html` and generated CSS is `site/design/assets/tokens.css`.

## Change safety

Before a redesign, inventory existing screens, components, interactions and approved screenshots. Reuse semantic tokens and existing component contracts. Change one component/page group at a time. Verify all themes and protected workflows after each batch. Do not silently replace the design system, rename tokens or remove UI features.
