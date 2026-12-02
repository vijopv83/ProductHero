# Product Prototype OS Starter — Design System Master

Version: 1.2
Status: Starter baseline; adapt and approve per project.
Default product context: enterprise workflow application / operations workspace.
Default stack: semantic HTML5 + Tailwind CSS + vanilla JavaScript.
Required themes: Light, Black & White (`mono`), Dark.

## Design intent

Task-first enterprise utility. The UI should explain what needs attention, who owns the next action, what decision is required and what evidence supports it. Use calm surfaces, strong hierarchy, restrained accent color, compact-but-readable data and predictable controls. Avoid marketing-style gradients, decorative cards and animation-heavy interactions in transactional workflows.

## Users and jobs

- Business user: complete an operational task accurately and understand its status.
- Reviewer/approver: inspect evidence, decide, and leave an auditable reason.
- Manager: monitor queues, exceptions, SLAs and outcomes.
- Developer/tester: inspect requirements, states, field rules and test IDs.

## Layout and density

- App shell: persistent navigation, contextual page title, role/theme controls.
- Work areas: prioritize queues, filters, data tables, detail panels and timelines.
- Default density: comfortable; use compact density for high-volume registers only when users benefit.
- Page content max width: 1440px unless the task needs full-width data visualization.
- Responsive: desktop sidebar collapses into a top/navigation pattern on narrow screens; tables scroll within labelled containers.

## Brand palette and theme strategy

Brand primitives: Navy, Orange, Blue, Green, Gold, Charcoal and Red. Semantic colors are assigned by role, not decoration. Light and Dark may use brand accents; Black & White is strictly neutral grayscale. Status must include text/icon, not color alone.

## Typography

System sans-serif by default. Use tabular numerals for amounts, IDs, percentages and metrics. Keep body text readable (14–16px), metadata no smaller than 12px, body line-height around 1.5. Do not introduce remote fonts unless approved and a system fallback is defined.

## Interaction

- Minimum practical target size: 44×44px.
- Visible focus for keyboard users.
- Labels stay visible; placeholders are supplementary.
- Inline validation is associated with the field and preserves user input.
- Dialogs have cancel/close, Escape behavior and focus restoration.
- Loading and disabled states explain what is happening and why.
- Reduced motion is respected.
- Theme switching does not reset business state.

## Shared component source

See `components.md`. Component tokens are generated from `tokens.json` into `tokens.css`. Do not edit generated CSS manually.

## Page override policy

Use `pages/` only for justified differences. Page overrides inherit this master and may not create parallel color/spacing systems or weaken accessibility and feature-preservation controls.

## Research provenance

This starter's visual rules are local enterprise defaults, not an upstream UI UX Pro Max search result. For a new real project, run the optional design intelligence process described in `../../references/ui-ux-pro-max-integration.md` when available, then record queries, evidence and approved changes in `decisions.md`.


## Design engineering controls

- Design brief: `brief.md`; each substantial surface has a composition spec and state matrix.
- Default knobs: craft 7/10, motion 2/10, density 7/10 for operational screens, design variance 3/10. Tune to task and user context; do not apply blindly.
- Modes: discover, shape, craft, redesign, critique-only, adapt, unhappy-states, polish and finalize.
- Design three materially different directions only when the direction is genuinely open; preserve the approved system for routine changes.
- Every page must be reviewed for information hierarchy, typography, surfaces, spacing, iconography, states, motion, microcopy, alignment and numeric/data formatting.
- Static UI hygiene and heuristic UX review are separate evidence types.
