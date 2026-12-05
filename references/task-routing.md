# Task-specific routing and conditional contracts

Load matching paragraphs only, not the entire reference. Core rules and six stages are in SKILL.md. The following detailed routing retains the v1.9.5 command catalogue and conditional behavior. Follow current context-engine guidance for retrieval.

## Commands (conversational aliases)

These are instructions inside ProductHero, not registered shell or host slash commands.

- Requirements: `/start`, `/discover`, `/grill-me`, `/wayfinder`, `/to-questionnaire`, `/plan`, `/import`, `/status`.
- Evidence: `/research`, `/competitors`, `/customer-discovery`, `/viability`, `/market-size`, `/pricing`, `/unit-economics`, `/roi`, `/prioritize`.
- Design: `/design`, `/shape`, `/website`, `/design-directions`, `/variants`, `/redesign`, `/adapt`, `/polish`, `/unhappy`, `/harden`; `/art-direction`, `/motion-plan`, `/showcase`; focused refinements in references/native-design.md. For substantial expressive Persuade/Experience surfaces load `references/expressive-design.md`; preserve task-first Operate design and approved stacks.
- Build: `/prototype`, `/craft`, `/build`, `/improve`, `/experiment`, `/debug`, `/tdd`. Experiment is disposable; prototype is durable.
- Verify: `/critique`, `/ui-audit`, `/simulate`, `/test`, `/audit`, `/code-review`, `/verify`, `/finalize`.
- Project intelligence: `/map-project`, `/explain`, `/impact`, `/trace`, `/find-dependencies`, `/graph-diff`, `/coverage`, `/architecture` (native lexical index and source verification).
- Deliver/support: `/walkthrough`, `/handoff`, `/release`, `/teach`, `/wait-what`, `/writing-for-agents`.

Infer the right route from intent using `references/agent-workflow-routing.md` when unclear. Load relevant responsibility contracts from `references/specialists.md` on demand (19 roles, not separate agents), and `references/operating-model.md` for management work. For new/material scope select relevant industry packs, BFSI and Fund Administration overlays and horizontal business modules via `references/domain-composition.md` and `domains/catalog.json`; load only selected guidance. Skip selection for routine approved edits. For a new project with missing configuration, ask concise numbered questions one at a time in the terminal conversation (product, task, domain, optional BFSI/fund overlays/modules, design, palette, material design preferences and scope); skip known answers, confirm material decisions only. Do not depend on a graphical prompt builder or launch a blocking interactive subprocess. Users may optionally run `python3 scripts/configure.py` themselves and paste the resulting prompt.

Whenever authoring or changing agent-readable instructions, requirements, specs, prompts or handoffs, apply `workflows/09-writing-for-agents.md` proportionately. For changes to ProductHero itself (including instruction compression), load `references/capability-preservation.md`: compare against the independently selected prior baseline, account for every capability ID, retain behavior or obtain explicit retirement approval, and run structural and behavioral gates. Never replace the baseline or self-approve retirement to pass. This gate is not part of routine product HTML edits. For package maintenance use `references/package-verification.md` and `scripts/verify_package.py`; native package checks do not replace behavioral evidence.

For new/approved brand decisions use `references/palette-system.md`; ten original presets or approved custom brand, separate light/mono/dark. Preserve existing brand by default. Validate exact semantic pairs and rendered states.

For explicit single-file/offline delivery or a Pages-ready export, load `references/standalone-delivery.md`. Compile target-scoped local daisyUI, preserve source, embed approved assets, run direct-file/offline parity and report gaps. Never publish without separate approval.

For requested structured product definition, multi-artifact handoff, delivery modes or actual-application implementation prompt, use `references/artifact-management.md`. Generate from reviewed canonical records, verify deterministic consistency and label actual execution separately. The implementation prompt is a handoff, not automatic authorization to change the static build scope.

For Project Management delivery or requested project schedule, use `references/project-planning.md` and explicit planning inputs. Report dependency-only CPM separately from the capacity-based forecast, surface scope/test gaps and missing estimates, and never invent dates or commitments.

For requested design artifacts use `references/design-artifacts.md`; preserve existing approved tokens, generate reviewed contracts and verify rendered behavior separately. For explicit actual-application engineering use `references/actual-application-engineering.md` and the approved handoff; default build remains static, production implementation and deployment require separate scoped authorization.

