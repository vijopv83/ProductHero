# 03 — UX and design

**Trigger:** Convert requirements into usable screens, workflows or components. Critique-only goes to verification without edits.

For substantial or uncertain UX work load [design engineering](../references/design-engineering.md), [design intelligence](../references/design-intelligence.md) and relevant [specialist contracts](../references/specialists.md). Choose task-appropriate architecture before selecting UI markup; reuse approved components.

1. Map actor/task and workflow states to screens, navigation and permitted actions. Classify surface: Persuade (public conversion), Operate (task completion), Read (comprehension), Experience (exploration). [Native design](../references/native-design.md) owns focused design commands and surface treatment; [design directions](../references/design-directions-catalog.md) only when direction is genuinely open.
2. Inspect existing design master and tokens first. For new applications select reusable IDs from `ui-kit/components.json` and use the [UI kit](../ui-kit/README.md) before generating bespoke components. Keep existing approved libraries intact. For new systems choose task-appropriate density, typography, palette, components and responsive behavior. [UI standard](../references/DESIGN.md) owns foundations/components/themes; [design intelligence](../references/design-intelligence.md) owns patterns/charts; [governance](../references/design-system-governance.md) owns token sources/change control.
3. For substantial screens define UI ID, persona/job, outcome/primary action, hierarchy, layout, responsive rules, components/data contracts, state matrix, linked requirements, role/permissions, keyboard/accessibility and acceptance checks. Include hover/focus/active/disabled/loading/empty/error/partial/conflict/offline/permission-denied/read-only/success and domain-specific transitions as applicable.
4. Preserve approved brand, tokens, UI behavior and controls. If direction is open, compare up to three materially distinct alternatives by task, clarity, accessibility, consistency, responsiveness and cost. Do not impose marketing layouts on operational apps. No random style rotation, forced imagery or fake proof.
5. Maintain Light/mono/Dark parity for application prototypes; actual or labelled authorized stand-ins, synthetic data, factual copy, visible financial precision, ownership, evidence and approval context.
6. For a new system/material redesign maintain master, editable tokens, generated CSS, component registry, justified overrides, rationale and preview. Reuse existing artifacts for smaller changes.

**Gate G2:** Screen/role/state coverage maps to approved requirements; material design direction accepted. Hand to build with acceptance. A design drawing alone is not implementation.

For new/material scope select archetypes and existing UI component IDs from applicable [domain composition](../references/domain-composition.md) guidance. Treat these as starting points, not fixed templates.

For new or materially redesigned expressive Persuade/Experience surfaces, load [expressive design](../references/expressive-design.md): one visual thesis, responsive storyboard, user-controlled interaction, motion classification, resource budget and fallback. Evaluate original directions from the catalogue. No third-party template copying; keep Operate task-first. Skip for routine approved edits.

For new/approved palette decisions load [native palette system](../references/palette-system.md). Use automatic/preserve by default; ask only material brand uncertainty. Keep mono grayscale and validate effective semantic pairs.

Use [native UI/UX lifecycle](../references/ui-ux/lifecycle.md) for design prevention, archetypes, full component states, role and mock data coherence, accessibility and responsive acceptance. Preserve existing approved tokens and palette. Design review precedes implementation; proposed design choices need material approval.

For requested canonical design deliverables load [design artifact delivery](../references/design-artifacts.md); use reviewed input, stable screen/component contracts and traceable tokens. Do not substitute a preview for rendered acceptance.
