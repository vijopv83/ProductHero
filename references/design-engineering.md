# Design engineering operating system

## Purpose

Design is an engineering discipline and a product decision, not a decorative pass. The output must fit the user, domain, task, risk, information density, brand and static HTML/Tailwind constraints.

## Routing modes

| Mode | Use when | Code changes? | Required output |
|---|---|---:|---|
| Discover | New product, unclear users or weak design brief | No | UX discovery summary and design brief |
| Shape | New screen or complex workflow | No | Wireframe, content inventory, screen/state matrix, open questions |
| Craft | Approved design brief and composition | Yes | Implemented screen/component and tests |
| Redesign | Existing screen needs improvement | Only after scope approval | Preservation inventory, refresh/reskin/rebuild recommendation, impact plan |
| Critique-only | User asks for review or score | No | Severity-ranked findings and evidence |
| Adapt | Responsive/mobile/tablet request | Yes, within scope | Breakpoint and touch behavior changes |
| Unhappy-states | Missing loading/empty/error/conflict/offline states | Yes, within scope | State coverage and recovery behavior |
| Polish | Existing screen needs refinement | Yes, within scope | Typography, rhythm, copy, icon, data-format and interaction refinements |
| Finalize | Release/readiness review | No automatic fixes | Gate report: PASS/FAIL/NOT RUN/MANUAL/BLOCKED |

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

## Persistent artifacts

Maintain `design-system/brief.md`, `MASTER.md`, `tokens.json`, generated `tokens.css`, `components.md`, `decisions.md`, `preview.html`, `pages/<page>.md`, and `specs/<surface>.md`. The project master is the source of truth. Page overrides may add only justified differences and must not silently fork global tokens.

## Specialist selection

Follow [Hallmark integration and specialist routing](hallmark-integration.md). ProductHero remains the design authority for internal apps. Apply transferable Hallmark review principles to app/component work, but use its external lint only within the corresponding scope; public-page styling is opt-in. Do not run both specialists' generators against the same surface.
