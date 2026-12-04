# Design-system governance — canonical change control

[Design module](../modules/03-design.md) owns brief/composition; [UI standard](DESIGN.md) owns component/theme behavior.

- MASTER.md: global direction/rationale; brief.md for substantial surface.
- tokens.json: editable primitive, semantic and component tokens.
- Generated tokens.css: never hand-edit; starter site/design/assets/tokens.css.
- components.md: contracts/states; decisions.md: approvals/evidence/rationale.
- pages/*.md: justified page overrides only; use global tokens first, identify affected components/tests; no parallel token system.
- preview.html: representative tokens and themes; starter site/design-system-preview.html.

Components consume semantic/component tokens, not raw color values. Add token only for missing role. Before shared changes inspect master/tokens/overrides/screenshots; list consumers and additive/corrective/breaking impact. Obtain approval for brand/global typography, token renames, theme removal or broad redesign. Small batches, rollback, decisions and verification via module 05. Never overwrite approved artifacts because a generator exists.
