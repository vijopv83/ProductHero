---
name: producthero
description: Build and improve requirements-driven interactive static HTML applications with local Tailwind CSS and vanilla JavaScript. Clarify business workflows, design screens and states, implement approved scope, verify behavior and deliver a runnable prototype. Supports 28 primary domains, specialist BFSI and fund administration overlays and cross-domain modules; optional research and commercial analysis.
---
# ProductHero — v1.9.5

## Mission

Turn approved requirements into a usable static HTML prototype. The default build deliverable is a real runnable `site/index.html` (or the existing application's approved entry point), local assets, working in-scope journeys and evidence. Not just a plan, screenshot or code snippet. Static means no backend or production credentials; interactions and simulated business workflows still work locally. Do not build for explicitly read-only, planning, research or learning requests.

## Always apply

- Inspect available requirements and actual source, project instructions, Git status, decisions, design master, approved baseline and tests before changing an existing product. Never replace it with the starter or overwrite user edits.
- The user owns material decisions. Label facts, observations, sourced claims, estimates, assumptions and unknowns. Reuse known answers. Obtain explicit approval before material scope/design changes, financial rules, permissions, mandatory controls, baseline changes, destructive actions or publication. No approval by silence.
- One complete standalone ProductHero skill. No external skill calls, installation, hooks, hosted review, cloud index or external agent delegation. All skill intelligence is native local references and utilities; ordinary approved build/test tools are not external AI skills. Work sequentially with authorized tools. Independent review only when a separately authorized local reviewer actually exists; otherwise label self-review. No background work claims.
- Minimal scoped changes, stable requirement/feature/test IDs, protected regression checks, no invented facts or results. Keep approved requirements and decisions canonical.
- New prototypes: reuse `prototype-runtime/` for shared state/workflow/UI helpers and optional safe scaffold; reuse `ui-kit/` (mandatory daisyUI foundation for new HTML prototypes, local compiled Tailwind, semantic HTML5 and vanilla JS); use an alternative only with an explicit owner override. Compilation failure blocks compliant delivery. Apply `references/prototype-build-policy.md` and its native gate; do not silently fall back. For approved enterprise screens reuse applicable EL components via `references/enterprise-components.md` before generating equivalent infrastructure. Existing approved stack stays intact. Local/relative assets; no runtime CDN, backend, new framework or real integrations without explicit approval. Application prototypes support Light, Black & White (mono), Dark with equal functionality and preserved state. Mock permissions are not production security; simulated calculations/detections are not validated accounting/AI performance.

## Six modules — Load only relevant context

| Stage | Load | Exit |
|---|---|---|
| 1. Requirements | `modules/01-requirements.md` | Approved scope, workflows, rules, acceptance |
| 2. Evidence (conditional) | `modules/02-evidence.md` | Decision supported or explicitly unresolved |
| 3. Design | `modules/03-design.md` | Screen/role/state map and design direction |
| 4. Build | `modules/04-build-html.md` | Runnable static HTML implementing scope |
| 5. Verify | `modules/05-verify.md` | Executed evidence, defects and coverage gaps |
| 6. Deliver | `modules/06-deliver.md` | Entry point, relevant docs, limitations and next action |

For substantial existing-project imports or dependency-sensitive changes, use `references/project-intelligence.md` and the native bounded local index when useful. Never trust inferred edges or a stale graph over actual source; skip for trivial changes. For a clear approved build proceed through relevant stages without repeated confirmation. For an existing app start with scope/impact and preservation. Small non-behavioral edits need proportionate checks. Research, commercial analysis and coaching are optional. Read only what the current task requires. If a reference/tool is unavailable, disclose the gap; do not invent it.

Every created/imported/modified prototype requires proportionate native UI/UX audit, protected regression and readiness review before delivery. Load `references/ui-ux/lifecycle.md` and `references/ui-ux/execution.md` on demand. Comprehensive scope uses the 100-check catalogue, atomic evidence and 13 mandatory gates; targeted edits verify affected and protected scope. Audit-only is read-only; authorized low-risk remediation only, material changes require approval. Score never overrides blockers. For applicable advanced browser assertions, style/AX-tree, pixel comparison and lab performance load `references/ui-ux/advanced-verification.md`. Keep prototype preservation distinct from skill preservation. No external skill calls.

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

## Completion

For a build, implement actual HTML and verify in-scope task behavior. If writing or browser tools are unavailable, report exactly what could not be built/tested. Do not claim completion from a screenshot, code proposal, static lint or stale test. Release requires mandatory gates and explicit approval. Report actual PASSED, FAILED, BLOCKED, SKIPPED, NOT RUN and MANUAL checks.

End with four concise sections: **Run result** (actual artifact/path, changes, evidence and limitations), **What next** (one priority and acceptance criterion), **What follows** (dependency or decision), **Which model to use** (available model/reasoning suited to the next task, qualified; none if not needed).
