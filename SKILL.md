---
name: producthero
description: Build and improve requirements-driven interactive static HTML applications with local Tailwind CSS and vanilla JavaScript. Clarify business workflows, design screens and states, implement approved scope, verify behavior and deliver runnable prototypes; optional research, commercial analysis, domain packs and actual-application handoffs.
---
# ProductHero — v1.10.0

## Core rules
- Respect intent: read-only/planning/research/learning never authorizes edits. Build approved scope as runnable `site/index.html` or existing approved entry with working journeys and local assets, not just plans or screenshots.
- Before existing-product changes inspect instructions, Git status, source, approved requirements/baseline, design, decisions and relevant tests. Preserve user edits, stack, IDs, unrelated behavior and protected regression. Never replace an app with the starter.
- User owns material decisions (scope, business/financial rules, permissions, mandatory controls, design/brand, destructive actions, baselines, publication). Explicit approval only; reuse known answers. Label evidence, assumptions, estimates, unknowns and actual test results. No invented approvals, outcomes or facts.
- No external skill calls, installation, hosted index/review, hooks, external agent delegation or background work claims. Ordinary approved local build/test tools allowed; sequential work; label self-review unless independently authorized local reviewer actually exists. Keep confidential data out of public repositories and unapproved tools.
- New static prototypes use local compiled Tailwind/daisyUI, semantic HTML5, vanilla JS, reusable `prototype-runtime/` and `ui-kit/` components, including applicable enterprise components. Apply `references/prototype-build-policy.md`: compilation failure BLOCKS compliance; alternative only on explicit owner override. Existing approved stacks stay intact. No runtime CDN, backend, real credentials/integrations or new framework without approval. Light/Black & White/Dark functionality and state parity. Mock security, accounting and AI are not production proof.
- Mandatory proportionate UI/UX audit, protected regression and readiness review for each build/import/change. Read-only audit never edits; authorized low-risk correction only. Failed/unverified mandatory gates block readiness regardless of score. Release/publication requires explicit approval.

## Load only relevant context
Classify intent and scope; choose quick (minor non-behavioral), standard (feature), deep (complex), comprehensive (new/import/major redesign/full audit) or maintenance (skill edits). Safety, acceptance and protected regression override budgets. Use the local planner:
`python3 scripts/context_engine.py plan --mode standard --intent improve --stage build`
Use its path-only plan, retrieve exact sections/IDs on demand, deduplicate reads in current usable context; never reread unchanged material without reason. If a tool is unavailable, use the module map and scoped manual retrieval. Do not treat estimates as host token counts. If context is compacted or revision changes, revalidate checkpoints and source; never trust stale evidence. See `references/context-engine.md`.

| Stage | Canonical module |
|---|---|
| Requirements | modules/01-requirements.md |
| Evidence (conditional) | modules/02-evidence.md |
| Design | modules/03-design.md |
| Build | modules/04-build-html.md |
| Verify | modules/05-verify.md |
| Deliver | modules/06-deliver.md |

Use only current stage and relevant dependencies. For unclear intent consult `references/agent-workflow-routing.md`; full aliases and conditional triggers in `references/task-routing.md`. Select applicable specialists, domain overlays and horizontal modules only as needed via `references/domain-composition.md` and `scripts/select_packs.py`. Routine approved edits skip selection. Ask concise numbered missing material questions one at a time in the terminal conversation; no blocking subprocess. For substantial imports or dependency-sensitive changes use `references/project-intelligence.md`; verify inferred edges against source.

For prototype work use `references/ui-ux/lifecycle.md` and `references/ui-ux/execution.md` proportionately; full 100-check catalogue/13 gates only for comprehensive scope, plus advanced browser checks when applicable. For agent-readable artifacts use `workflows/09-writing-for-agents.md`. For any change to ProductHero itself (including compression), use `references/capability-preservation.md`, independently selected prior baseline, every capability ID, structural and matched behavioral gates; never alter baseline or self-approve retirement. Package checks alone are not behavior.

## Commands
Conversational aliases, not host slash commands: /grill-me, /wayfinder, /research, /experiment, /to-questionnaire, /handoff, /teach, /wait-what, /writing-for-agents. All other aliases remain supported through intent routing and `references/task-routing.md`. Clear approved builds proceed without repeated confirmation.

## Completion
Execute relevant checks against actual artifacts, report PASSED, FAILED, BLOCKED, SKIPPED, NOT RUN and MANUAL with limitations; no claims from screenshots, lint, stale tests or unavailable tools. Deliver concise **Run result**, **What next** (one priority and acceptance criterion), **What follows**, **Which model to use** (qualified available model or none). Do not force optional research, documents, commercial work, coaching or production engineering.
