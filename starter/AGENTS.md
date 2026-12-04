# Project instructions

Use Product Prototype OS SKILL.md and references. Inspect the actual project and last approved Git commit before edits. Protect prior behavior and tests; no unrelated redesign or removal.

## Design-system source of truth

- Read `design-system/MASTER.md`, `tokens.json`, `components.md`, `decisions.md` and relevant page overrides before UI work.
- `tokens.json` is the editable source; regenerate `site/design/assets/tokens.css` using `scripts/generate_design_tokens.py`. Never hand-edit generated CSS.
- Keep Light, Black & White (`mono`) and Dark functionally equivalent. Theme changes must preserve workflow/form state.
- Add page overrides only when the task has a documented reason. Do not force-overwrite approved design decisions.
- Use semantic/component tokens, native HTML, compiled Tailwind and vanilla JavaScript by default. No React or runtime CDN unless approved.

Update `spec/project.json` and regenerate docs with the Product Prototype OS document generator. Run protected and candidate browser regression plus design-token validation. Never expose actual client data in `site/`. The starter baseline is an example, not a client's approval. Record real approvals separately.

## Commercial workspace

- For new products, new segments or material investment decisions, read `commercial/README.md`, `commercial/project.json`, the evidence register and relevant templates before recommending build/pivot/stop.
- Keep facts, customer-reported evidence, estimates, assumptions and unknowns separate. Never fabricate interviews, competitor prices, customer commitments or market size.
- Use `scripts/commercial/generate_commercial_docs.py` to derive commercial Markdown from `commercial/project.json`; missing values must remain explicit.
- Run the commercial calculators only with verified or clearly labelled assumptions. Preserve formula definitions, units, periods, currency and exclusions.
- Mandatory legal, regulatory, security, safety, audit, data-integrity and core controls cannot be traded off by RICE scores.
- Commercial examples are illustrative; do not copy their numbers into a real business case.

## Discovery, research and handoff

- Route vague requirements through `workflows/01-grill-me.md`; do not draft an implementation plan before key decisions are clear.
- Use `starter/wayfinding/MAP.md` for multi-session decision work. Decision tickets resolve questions; they are not implementation tasks.
- Use `workflows/03-research.md` for bounded, cited research. Record freshness and do not recursively delegate research.
- Keep disposable experiments under `experiments/` separate from the durable stakeholder prototype under `site/`.
- Use targeted questionnaires when answers belong to a client/domain expert; never guess those answers.
- Use `GLOSSARY.md` and ADRs as canonical project language/decision records.
- Create a handoff only when work must move to another context/person/repository; redact secrets and link canonical docs.

## Native engineering discipline

Read ProductHero's `references/native-engineering.md` from the installed skill for behavioral changes, debugging and review. State assumptions, protect user edits, use minimum scoped implementation, observe valid Red/Green and rerun affected protected tests. A harness failure is not Red. Separate spec compliance from code quality; label self-review. Record fresh evidence and blockers. No external skill calls or automatic integration/deployment.
