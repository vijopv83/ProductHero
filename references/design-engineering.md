# Design engineering — composition detail

[Design module](../modules/03-design.md) owns acceptance. [Native design](native-design.md) owns commands and surface craft; [UI standard](DESIGN.md) foundations; [governance](design-system-governance.md) tokens. Load this detail for substantial work.

## Discovery knobs

Use only when useful; defaults are chosen from product context.

- `CRAFT_LEVEL`: 1–10; default 7. Controls finish depth and visual refinement.
- `MOTION_LEVEL`: 1–10; default 2 for enterprise/BFSI operations. Use motion only to communicate state, hierarchy or continuity. Always respect `prefers-reduced-motion`.
- `VISUAL_DENSITY`: 1–10; default 7 for operational dashboards. Dense does not mean tiny text or cramped controls.
- `DESIGN_VARIANCE`: 1–10; default 3 for established enterprise products. Raise only when visual direction is open or the user asks for a bolder concept.

Do not interrogate the user about all four knobs. Infer defaults and ask only if the choice materially affects the design.

## Taste-first direction exploration

When the design direction is genuinely open, create three materially different candidates:

1. **Operational clarity** — task-first, restrained, dense but scannable; suitable for BFSI, fund operations and internal tools.
2. **Editorial/analytical** — strong typography, narrative hierarchy and data explanation; suitable for research, reporting and investor communication.
3. **Command/monitoring** — real-time signals, prioritized incidents and situational awareness; suitable for Vision AI and operational control rooms.

These are starting archetypes, not mandatory presets. Adapt them to the actual product. Compare each against user task fit, information density, trust, accessibility, brand, responsiveness, implementation cost and maintainability. Recommend one and explain trade-offs. Do not make three superficial color variants and call them three concepts. For a small improvement or existing approved design system, skip variant exploration.

## Composition spec

Before coding a substantial surface, define:

- surface ID, page name and domain;
- primary persona and job-to-be-done;
- user outcome and primary action;
- information hierarchy (primary / supporting / contextual / deep detail);
- layout skeleton and responsive behavior;
- component inventory and data contracts;
- state lattice and recovery actions;
- linked requirements, rules and workflow IDs;
- theme behavior for Light, Black & White and Dark;
- accessibility and keyboard expectations;
- acceptance checks and evidence to collect.

## Design hierarchy

1. Primary user task and business correctness.
2. Security, privacy, trust and accessibility.
3. Information architecture and task clarity.
4. Content accuracy and domain terminology.
5. Existing approved design system and brand.
6. Visual distinction and polish.

A visual novelty must never outrank a critical business control or obscure a required action.

## Three-layer tokens

- Primitive: raw palette, type scale, spacing, radius, elevation, motion values.
- Semantic: surface, text, border, action, focus, status, chart and overlay roles.
- Component: button, input, table, navigation, alert, dialog and domain component tokens.

Light, mono and dark themes must each be intentionally specified. Avoid pure black text on white if it creates harsh contrast; use the approved semantic foreground. Do not rely on hue alone for status.

## Surface archetypes

Choose from or adapt: operational work queue, financial workstation, maker-checker review, multi-step wizard, investor portal, fund accounting/reconciliation, NAV close, analytics/reporting, surveillance command center, camera detail, incident review, public landing page, settings/configuration.

Marketing landing pages may use a five-part scaffold (hero, proof, features, pricing/offer, CTA) only when suitable. Do not apply marketing-page structure to internal operational applications.

Reuse approved components or ProductHero UI kit before bespoke HTML. Record the composition contract in the existing design spec, not a duplicate design master.

For substantial Persuade/Experience work, extend the existing composition spec with the original art-direction, storyboard and motion contract in [expressive design](expressive-design.md). Select up to three task-appropriate directions, not only the three enterprise-oriented examples above. Preserve approved business/interaction contracts.
