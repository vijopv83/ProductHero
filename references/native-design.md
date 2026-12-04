# ProductHero native design studio

This is a self-contained ProductHero workflow. No external design skill, installation, API, theme catalogue, hooks, submodule or external executable is needed. Read design-engineering.md, design-intelligence.md, DESIGN.md and design-system-governance.md only as needed. Business truth, approved controls, scope, accessibility, privacy and canonical design tokens take precedence over visual preference.

## Choose the task and surface

| Surface mode | Primary outcome | Design approach |
|---|---|---|
| Persuade | Visitor takes a meaningful action | Clear offer, credible evidence, one primary conversion goal, deliberate visual hierarchy |
| Operate | Operator completes a task accurately | Familiar controls, dense scannable data, state feedback, recovery and accessible keyboard paths |
| Read | Reader understands information | Strong headings, readable measure, context, navigation, tables and examples |
| Experience | Visitor explores or demonstrates an artifact | Meaningful interaction, controlled visual ambition, accessible fallbacks and performance |

Classify per surface, not per product. A banking product's landing page is Persuade; its audit workbench is Operate; its procedure manual is Read. Scope is page, application/workflow or individual component. Existing designs default to preservation, not redesign. Ask only for missing material facts. If the user requests critique or audit, no source edits.

## Native commands (conversational aliases)

| Command | Action / output |
|---|---|
| design, shape | Design brief, task map, hierarchy, composition and state matrix before implementation |
| website | Persuade page: offer, audience, proof inventory, primary action and section plan |
| art-direction | Original visual thesis, section storyboard and responsive hierarchy using expressive-design.md when applicable |
| motion-plan | Purpose, input, state, interruption, fallback, budget and test per effect; no implementation unless authorized |
| showcase | Implement approved original interactive demonstration with accessible alternative and measured checks |
| design-directions | Three materially different directions when genuinely open; compare against task and brand, recommend one |
| critique | Read-only heuristic/task-based review; evidence, severity, affected persona and acceptance criteria |
| ui-audit | Read-only technical review: accessibility, responsive, tokens, implementation integrity, performance |
| harden, unhappy | Handle extreme/empty data, invalid input, loading, conflict, duplicate actions, offline, permission denial and recovery |
| clarify | Improve UX copy; protect consent, legal, financial and regulatory wording |
| distill, quieter | Remove visual noise, not requirements or controls |
| layout, typeset, colorize, bolder | Scoped hierarchy, spacing, typography or palette changes within approved tokens |
| adapt | Device, zoom, touch, keyboard, locale, long-text and overflow behavior |
| optimize | Measure and improve loading/rendering or resource usage; record setup and before/after |
| onboard | First-use path, empty states and actionable help |
| polish, animate, delight | Consistent details, purposeful feedback, reduced-motion support |
| document-design, extract | Reconcile canonical design master, token definitions and component registry; do not overwrite silently |
| variants | Produce up to three comparable local/disposable variants, using approved content and functionality; user selects before implementation |
| redesign | Explicitly approved restyle, layout rework or rebuild; preservation inventory and diff required |
| craft, prototype | Implement approved composition in existing stack or standard static HTML/Tailwind/JS |
| finalize | Read-only evidence-based release readiness review |

Plain language maps to the same workflows. No command executes a third-party skill. Old external-skill aliases are retired: ask ProductHero for the outcome instead. Variant work uses a disposable branch or separate files; no live injection, automatic hot-swap or production source writeback.

## Execution routing

[Design](../modules/03-design.md) owns inspection, screen/state mapping and direction; [build](../modules/04-build-html.md) owns implementation; [verify](../modules/05-verify.md) owns checks/findings. This reference owns command contract and surface craft.

## Surface-specific design standards

**Website / Persuade:** identify the buyer and primary conversion action; use clear specific copy, real or labeled licensed stand-ins, actual product screenshots, trustworthy proof and a category-appropriate page structure. A lead form, demo request, purchase or booking must behave honestly; no fake success. Organize around the visitor's decision, not a fixed sequence of repeated generic cards. Review the first screen at desktop and mobile, readability, balanced gutters, navigation, responsive images, meaningful CTA and the complete conversion flow. Marketing conventions are contextual, not mandatory for applications.

**Application / Operate:** use familiar task shells, tables where comparison matters, filters and ownership, visible status and next action, stable navigation, progressive disclosure and purposeful dialogs. Preserve visible financial precision, currency, effective dates, control/approval context and audit trails. Keep primary action unmistakable; preserve necessary data density; no decorative hero, forced photography or arbitrary word budgets. Use text/icon/shape as well as color for status. Provide actionable loading, empty, full, error, partial, stale/conflict, offline, permission-denied and read-only behavior as applicable. No mock behavior presented as production capability.

**Component:** define input/output, accessible name, data contract, keyboard and focus rules, default/hover/focus/active/disabled/loading/error/success states where applicable, variants and acceptance tests. Show state examples in the existing local preview; distinguish simulated state fixtures from implemented workflow behavior. Do not change IDs, event contracts or validation silently.

**Read and Experience:** prioritize comprehension or the artifact; design prose/diagram structure and accessible alternatives. Performance and reduced-motion controls remain mandatory; no gratuitous effects on operational surfaces.

## Quality classification

Use module 05 and quality-gates.md for Mandatory, contextual and finish findings. Visual preferences cannot override business or accessibility controls.

## Local tooling

Run from the skill root with Python 3.10+ (standard library only for static scanning):
```bash
python3 scripts/design_scan.py /path/to/project/site --json
python3 scripts/design_scan.py /path/to/project/site --snapshot /path/to/evidence/before.json
python3 scripts/design_scan.py /path/to/project/site --baseline /path/to/evidence/before.json --json
```

Use the same target directory before/after and keep snapshots outside the public site. Snapshot creation is an explicit baseline action, never silently refresh it. The scanner wraps the included static hygiene checker, checks target/readability, and compares selected HTML identifiers, links, named fields, event/test attributes and counts. It does not interpret JS behavior, dynamically rendered DOM, financial correctness or browser contrast. Exit 0: no critical findings or detected removals; 1: critical findings or selected contract removals; 2: target/snapshot/scan error. Warnings/major findings remain open even with exit 0. Review all findings and actual browser tests separately. Do not confuse structural preservation with complete functional regression. Use local browser/Playwright if authorized and installed; otherwise mark browser checks BLOCKED or NOT RUN. No network needed for this static scan.

## Stop conditions

Read-only tasks end at findings and prioritized remediation. Planning ends at approved direction. Implementation ends at evidence and unresolved gaps. No unsupported claim that a website is deployed, audited as compliant or conversion-tested.

For substantial expressive public websites or interactive demos load [expressive design](expressive-design.md). Do not automatically apply its motion patterns to Operate surfaces or routine changes.
