# ProductHero

**Requirements → working static HTML application.**

One standalone AI skill for product owners, business analysts, designers, developers and QA. Clarify requirements, design, build, verify and deliver a runnable prototype; improve existing apps without losing approved behavior.

## ProductHero at a glance

**One native skill.** 28 primary domains, 12 BFSI overlays, 20 Fund Administration overlays and 16 cross-domain business modules (76 intelligence packs); 130 registered capability contracts; 19 specialist responsibility contracts; six development modules; four design modes, 18 design directions, ten original colour palettes and three application appearances. 13 reusable UI kit examples, seven runtime patterns and five initial Enterprise Component Lab patterns. No external AI skill calls or Git submodules.

| Feature area | What ProductHero provides | How to use |
|---|---|---|
| Requirements & delivery planning | Guided discovery, stakeholder questionnaires, decision maps, actors, rules, permissions, state and exception modelling, backlog, risks and traceability | /discover, /grill-me, /plan; [requirements](modules/01-requirements.md) |
| Research & commercial intelligence | Competitor/product research, viability, buyer discovery, market sizing, pricing, unit economics, break-even, ROI, scenario analysis and mandatory-control-aware prioritization | /research, /viability, /pricing, /roi; [commercial guide](commercial/README.md) |
| Domain composition | Select one primary domain, optional secondary domains, overlays and business modules; deduplicate approved rules and load relevant references only | [Domain catalogue](#domain-and-design), [terminal questionnaire](#interactive-prompt-builder-terminal) |
| UI/UX & design | Task-based layout, UX discovery, design systems, responsive states, themes, original art direction, motion, palette and custom-brand validation | /design, /website, /art-direction, /motion-plan, /showcase; [design](modules/03-design.md) |
| Working HTML implementation | Static HTML/CSS/JS, local reusable UI and runtime, synthetic fixtures, resettable scenarios, navigation, workflows and simulations | /build, /prototype, /improve; [build](modules/04-build-html.md) |
| Existing project intelligence | Optional local lexical source index, freshness, bounded relationships, change candidates and snapshot diff; actual source verification required | /map-project, /impact, /trace, /graph-diff; [project intelligence](references/project-intelligence.md) |
| Quality & change protection | Reproduce defects, TDD, small diffs, functional and protected regression, persona simulation, accessibility/visual review, evidence status | /debug, /tdd, /test, /verify; [verification](modules/05-verify.md) |
| Documentation & transfer | Relevant BRD/PRD/SRS, workflow/role/state maps, test cases, RTM, walkthrough, canonical handoff and release approval | /walkthrough, /handoff, /release; [output contract](references/output-contract.md) |
| Learning & maintainability | Teaching, plain-language explanation, agent-readable instruction quality, selective context and capability-preservation gate | /teach, /wait-what, /writing-for-agents; [preservation](references/capability-preservation.md) |

**What is actually included:** instructions, domain guidance, templates, runnable example code, local scripts and authored tests. Domain packs and design directions are not prebuilt applications or validated universal policies. v1.9.2 CI core and browser jobs passed after correcting a dialog assertion; v1.9.4 CI passed both jobs and resolved prior enterprise failures; v1.9.5 advanced verification and behavioral validation remain outstanding; see [current verification status](#current-verification-status).

## Contents

- [Install and invoke](#install-and-invoke)
- [Interactive terminal questionnaire](#interactive-prompt-builder-terminal)
- [Six development modules](#six-modules) and [commands](#commands)
- [Complete domain catalogue and design](#domain-and-design)
- [Reusable UI foundation](#reusable-ui-foundation), [colour palettes](#colour-palettes-and-custom-brand) and [runtime/scaffold](#reusable-prototype-runtime-and-new-project-scaffold)
- [Native project intelligence](#native-project-intelligence-for-existing-applications)
- [Complete feature inventory](#complete-feature-inventory)
- [Validation](#validation) and [capability preservation](#skill-maintenance-capability-preservation-gate)

## Standalone by design

ProductHero is one skill with internal references, modules, components and original local utilities. Do not install or invoke external AI skills, including Graphify, Taste, Hallmark, Impeccable or Superpowers, to use it. No external agent delegation, hook, graph database, cloud indexing or required model API. Ordinary approved build/test tools (Python, Node, local Tailwind/daisyUI build, browser/Playwright) are not AI skills. Optional tooling limitations must be reported; do not silently substitute another skill.

### Native project intelligence for existing applications

For substantial existing HTML applications, use the [local project intelligence method](references/project-intelligence.md) rather than repeatedly reading the whole application. It is an independently authored, bounded lexical index inspired by the general knowledge-graph approach, not a Graphify integration or AST-equivalent clone.

From the ProductHero installation:

```bash
node scripts/project-intelligence.cjs build /path/to/product before \
  site/index.html site/assets/app.js spec/requirements.md
node scripts/project-intelligence.cjs query /path/to/product before "REQ-001"
node scripts/project-intelligence.cjs impact /path/to/product before "submit"
node scripts/project-intelligence.cjs trace /path/to/product before "TC-001"
node scripts/project-intelligence.cjs check /path/to/product before
```

Supply only actual reviewed files (the above paths are examples). JSON and searchable HTML snapshots go to the actual product's private .producthero/intelligence/ folder. No automatic overwrite, commit, publish, network or external skill. Inspect exclusions, source lines, inferred/ambiguous relationships and unresolved edges. Stale snapshots fail queries; rebuild with a new name. Never treat an absent graph edge or trace-ID mention as proof of no impact or test coverage.

After the approved change, build a second snapshot with the same reviewed scope (or record why it differs), then run:

```bash
node scripts/project-intelligence.cjs diff /path/to/product before after
node scripts/project-intelligence.test.cjs
```

Open the local before.html or after.html for the relationship explorer. Core tests were exercised in a JavaScript sandbox with path/assertion shims; native CLI filesystem and rendered browser checks are pending. No measured context savings or full Graphify parity. For confidential applications, never index secrets or actual customer data and never publish derived graphs. Skip this optional index for simple changes.

In Codex, ask ProductHero: "Map the relevant local HTML, JS, CSS and approved requirement IDs for this change. Use the native index if useful, confirm actual source dependencies, preserve protected behavior and execute applicable regression tests." No external skill is required.

## What it builds

Semantic HTML5, local compiled Tailwind CSS, vanilla JavaScript by default. Working navigation, forms, tables, validations, roles, approvals and transitions according to approved requirements. Light/Black & White/Dark application themes, responsive layouts, accessible interactions, synthetic scenarios/reset, traceability and test evidence. No backend, real credentials, runtime CDN or production integration by default. No external skills.

## Native UI/UX audit and quality gate

[Lifecycle and design intelligence](references/ui-ux/lifecycle.md) · [100-check catalogue](references/ui-ux/audit-catalog.json) · [Execution and schemas](references/ui-ux/execution.md) · [40-criterion acceptance matrix](references/ui-ux/acceptance.md).

Every build/import/change requires proportionate audit and preservation. 20 categories, 100 core checks, 40/35/25 points, explicit atomic instances, evidence, approved NA, quality and verification coverage. Thirteen mandatory delivery gates override score. Targeted work does not force unnecessary browser permutations, but untested checks are not passed. Existing palettes, domains and design contracts retained. No TestHero or external AI skill. Separate prototype preservation from skill preservation.

```bash
python3 scripts/configure.py --extended
# Save/reuse approved preferences with --save-preferences NEW.json / --reuse-preferences FILE.json
node scripts/ui-audit.cjs template /path/to/new-audit.json
# Fill actual metadata, scope instances, results, findings, gates and approvals.
node scripts/ui-audit.cjs score /path/to/audit.json /path/to/new-results.json /path/to/new-report.html
python3 scripts/ui_audit_browser.py /path/to/browser-plan.json /path/to/new-evidence
node scripts/ui-audit.cjs preserve /path/to/before.json /path/to/after.json /path/to/decisions.json
node scripts/ui-audit.cjs visual-diff /path/to/before/visual-manifest.json /path/to/after/visual-manifest.json
```

Use local synthetic product workspace; do not publish private evidence. Browser observations include screenshots, selected heuristic issues, viewport/theme and console/resource errors; no automatic core PASS. Visual compare exact hashes/context, not pixel diff. Scope/evidence/approval truth requires actual reviewer. The score CLI generates a standalone HTML report and JSON; not full WCAG, workflow or production certification. Read-only audit does not modify application; authorized low-risk correction and retest use existing engineering workflow. Use in Codex: `$producthero` + "Audit this existing HTML against the applicable 100-point framework; preserve source and report actual evidence." Or "Audit and correct authorized low-risk visual defects, preserve approved workflows, retest and produce readiness verdict." See the matrix for missing automation.

### Advanced UI/UX evidence (v1.9.5)

[Advanced verification guide](references/ui-ux/advanced-verification.md). The v1.9.4 CI run [47412391883](https://github.com/vijopv83/ProductHero/actions/runs/47412391883) passed both jobs: 495 structural checks, 52 Python tests, 15 commercial tests, all four enterprise browser tests, scaffold 2/2, workbench 6/6, palette and seeded audit fixture; local CSS compiled. v1.9.5 adds explicit computed-style groups, AX-tree and keyboard observations, role/state/count and exact integer total assertions, hash-verified exact pixel diffs with images, bounded repeat timing/heap measurements and screen heatmap/scope-matched previous record comparison. Broader acceptance pending; no complete WCAG, production performance, leak-free or automatic remediation claim.

```bash
python3 -m pip install -r starter/requirements-dev.txt -r requirements-ui-audit.txt
python3 -m playwright install chromium
python3 scripts/ui_audit_browser.py /path/to/plan.json /path/to/new-evidence
python3 scripts/ui_visual_diff.py /path/to/before/visual-manifest.json /path/to/after/visual-manifest.json /path/to/new-diff
node scripts/ui-audit.cjs score /path/to/current.json /path/to/new-result.json /path/to/new-report.html /path/to/previous.json
```

The optional previous record is recomputed and score differences only shown when declared scope and instances/exclusions match. New pixel report includes before/after/difference images for changed same-context cases; no automatic approval. Original commands still work. New native CLI and expanded synthetic defect/remediation browser tests integrated in runner. 24 scoring assertions passed JS isolate; fresh CI pending. See [acceptance matrix](references/ui-ux/acceptance.md).

## Enterprise Component Lab

[Live local HTML gallery](ui-kit/site/enterprise.html) · [API and reuse guide](references/enterprise-components.md) · [component registry](ui-kit/enterprise-components.json).

Five original, reusable implementation patterns supplement the existing UI kit and runtime:

| ID | Component | API |
|---|---|---|
| EL-101 | Collapsible shell and breadcrumb | `bindShell` |
| EL-102 | Advanced selectable data grid | `mountGrid` |
| EL-103 | Schema-driven conditional form | `mountForm` |
| EL-104 | Searchable native selection | `mountChoice` |
| EL-105 | Exact decimal currency and percentage inputs | `minorUnits / formatMinor / mountForm` |

The grid supports text search, a status filter, sorting, pagination, column visibility and explicit cross-page bulk selection. Conditional forms omit hidden fields from submission; exact decimal utilities reject excess precision instead of silently rounding. Searchable single selection uses a native select. Shell uses anchor navigation, not a full router. Copy the relevant library/CSS and wire approved product rules and callbacks; no backend or external AI skills. Open on macOS: `open ui-kit/site/enterprise.html`. Rebuild local CSS after the changed scan inventory. Native core and browser tests are in the unified runner; 16 pure-function assertions passed in a JS isolate, fresh CI pending. This is the initial set, not the completed component library.

## Reusable UI foundation

New prototypes prefer [ProductHero UI kit](ui-kit/README.md) with pinned daisyUI 5.8.3, Tailwind 4.1.18 and local HTML/JS. Reuse the [13 registered component patterns](ui-kit/components.json) and inspect the [workbench](ui-kit/site/index.html) rather than generating routine markup repeatedly. Existing products retain their approved UI stack. Compile once with `cd ui-kit && npm install && npm run build && npm run check`; store the generated CSS locally and regenerate when classes change. This candidate has original fallback CSS, but daisyUI compilation/lockfile are pending. No runtime CDN. Theme parity and real browser tests are required. No measured time saving yet.

## Colour palettes and custom brand

Ten original palettes: Luxury Editorial; Industrial Precision; Creative Studio; AI Future; Organic Minimalism; Financial Confidence; Warm Hospitality; Monochrome Editorial; Modern Commerce; Contemporary Coastal. They are not SmartDuke template extracts. Independent of appearance (Light, Black & White, Dark) and design direction. Existing approved brand takes precedence.

Preview locally: `open ui-kit/site/palettes.html` on macOS (or open the file in your browser). New scaffold offers a palette selector; the original default remains available. Terminal questionnaire `python3 scripts/configure.py` asks for a palette for build/improve tasks. Automatic/preserve is the default; review does not ask for a new colour palette.

```bash
node ui-kit/palettes/build.cjs --check
node ui-kit/palettes/test.cjs
```

The 30 built-in palette/appearance variants have 1,320 computed checks (44 per variant). Minimum text ratio 4.7015:1; non-text 3.2050:1. These are declared opaque token pair calculations, not certification of rendered UI. See [full contrast report](ui-kit/palettes/contrast-report.json) and [palette system](references/palette-system.md).

For approved custom brand, copy [example JSON](ui-kit/palettes/custom.example.json) into the product workspace, choose a custom- ID and set exact mode-specific semantic overrides:

```bash
node ui-kit/palettes/build.cjs custom /path/to/brand.json /path/to/new-brand.css
```

All modes are validated before writing a new file. Invalid contrast, non-grayscale mono and unknown tokens are rejected. No silent colour changes or overwrite. Load the output after foundation and use its custom ID. Existing brand files remain authoritative; resolve any contrast conflict with owner. Actual browser checks still required.

## Reusable prototype runtime and new-project scaffold

For new projects use the [runtime foundation](prototype-runtime/README.md) alongside the existing 13 UI kit examples. Seven runtime patterns (scoped data table, keyboard tabs, disclosure, live feedback, CSV export, theme and native dialog) share reusable state, validation, transitions and synthetic history utilities. They are not a complete component library or production security/accounting layer.

From the skill checkout:

```bash
cd ~/.agents/skills/producthero/ui-kit
npm install
npm run build
npm run check
cd ..
python3 scripts/scaffold.py ~/my-new-prototype
python3 -m http.server 8000 --directory ~/my-new-prototype/site
```

Open http://localhost:8000. The destination must not already exist and its parent must exist. If CSS compilation is blocked, explicitly use `python3 scripts/scaffold.py ~/my-new-prototype --allow-fallback` to use original local CSS (not compiled daisyUI). The scaffold refuses a stale or mismatched compiled build. Use a new path; do not overwrite an existing application. New class usage requires recompilation. The scaffold example is a synthetic review workflow, not your completed product.

Then open the product workspace in Codex:

```text
$producthero

Inspect the approved requirements. Reuse the runtime and existing UI
components. Replace the illustrative workflow and data with our approved
roles, rules, screens, exceptions and tests. Ask only material gaps.
Implement working HTML, not just a specification. Preserve existing
approved features and report actual verification evidence.
```

Test the skill runtime: `node prototype-runtime/tests/core.test.cjs`. For the scaffold example start the local server and run `python3 prototype-runtime/tests/test_browser.py` with approved Python Playwright/Chromium prerequisites. The current candidate has ten core cases exercised in a JavaScript sandbox with assertion shim; native Node, scaffold Python and browser execution are pending. No measured effort reduction.

## Install and invoke

### Codex

The v1.9.5 candidate is on [draft PR #3](https://github.com/vijopv83/ProductHero/pull/3) until approved and merged. Fresh personal installation (destination must not exist):

```bash
mkdir -p ~/.agents/skills
git clone --branch feature/taste-skill-integration \
  https://github.com/vijopv83/ProductHero.git \
  ~/.agents/skills/producthero
```

Update an existing personal installation (inspect the current branch and local modifications first; the following assumes the candidate branch is checked out and the pull can fast-forward):

```bash
cd ~/.agents/skills/producthero
git status
git branch --show-current
git pull --ff-only origin feature/taste-skill-integration
cat VERSION
```

Expected candidate version: `1.9.5`. Stop if Git reports conflicts or local modifications that require review; do not reset or overwrite them. Restart the Codex session if skill discovery is stale.

Project scope: use .agents/skills/producthero under the product root. For an existing clone inspect status and branch first; preserve local changes. Verify VERSION and SKILL.md name. After merge use approved main revision. Open the **actual product repository** in Codex, not the skill repository. Send:

```text
$producthero

Build an interactive static HTML application based on the requirements
in this project. Inspect the files and clarify only material gaps.
Preserve approved functionality and business rules. Use the simplest
sufficient implementation. Deliver the runnable HTML and test evidence.
```

The invocation is an agent prompt, not a terminal command. Slash aliases are conversational instructions, not registered host commands. If rejected, use ordinary language.

### ChatGPT Projects and other agents

Make [SKILL.md](SKILL.md), [modules](modules/) and task-specific references available as project sources or authorized repository context. Add requirements, existing HTML, screenshots and decisions. Project instructions: “Follow ProductHero SKILL.md. Load only relevant modules. Build actual static HTML when requested; protect approved requirements, functionality and tests. No external skill calls. Report actual evidence and blockers.”

This is context-based usage, not automatic native installation. File editing, execution and browser tests depend on authorized tools. Other agents use their supported skill mechanism or read SKILL.md directly. Do not assume ZIP contents are automatically loaded.

Runtime prerequisites: Git for clone/update; Python 3.10+ for included scripts; Node for native palette and project-intelligence utilities and runtime checks; Node/npm for local Tailwind/daisyUI compilation; Python Playwright/Chromium for browser tests. Ordinary tooling, not external skills. Keep approved existing stack.

## Six modules

| Module | Output | When |
|---|---|---|
| [01 Requirements](modules/01-requirements.md) | Scope, rules, workflows, roles, acceptance | Affected requirements |
| [02 Evidence](modules/02-evidence.md) | Research/viability decision | Material uncertainty/investment only |
| [03 Design](modules/03-design.md) | Screen/state map, components | New/changed UI |
| [04 Build HTML](modules/04-build-html.md) | Runnable entry point and behavior | Approved build/change |
| [05 Verify](modules/05-verify.md) | Test evidence and regression | Build/defect/review |
| [06 Deliver](modules/06-deliver.md) | HTML, relevant docs, limitations | Artifact/handoff |

Use relevant stages, not mandatory waterfall. Approved requirements? Proceed within scope. Typo? Minimal edit and diff check. Research, critique and planning are read-only unless edits authorized.

## Commands

| Goal | Conversation prefixes |
|---|---|
| Understand/plan | /start, /discover, /grill-me, /wayfinder, /to-questionnaire, /plan, /import, /status |
| Research/commercial | /research, /competitors, /customer-discovery, /viability, /market-size, /pricing, /unit-economics, /roi, /prioritize |
| Design | /design, /shape, /website, /design-directions, /variants, /redesign, /adapt, /polish, /harden, /unhappy, /art-direction, /motion-plan, /showcase |
| Build/fix | /prototype, /build, /craft, /improve, /experiment, /debug, /tdd |
| Review/test | /critique, /ui-audit, /simulate, /test, /audit, /code-review, /verify, /finalize |
| Project intelligence | /map-project, /explain, /impact, /trace, /find-dependencies, /graph-diff, /coverage, /architecture |
| Deliver/support | /walkthrough, /handoff, /release, /teach, /wait-what, /writing-for-agents |

Focused actions (clarify, distill, layout, typeset, optimize, onboard etc.) in [native design](references/native-design.md). No separate skills.

## Copy-ready prompts

### New HTML product

```text
Use ProductHero /build.
Product: [name and problem]
Requirements: [files or approved list]
Roles: [actors and permissions]
Workflows: [main and exception paths]
Rules: [calculations, transitions, validations]
Constraints: [brand, devices, data, exclusions]
Output: interactive static HTML, local assets, runnable entry point.

Clarify material gaps only. Map requirements to screens/actions/tests.
Obtain necessary scope/design approval. Use synthetic data, three
application themes and resettable scenarios. Implement actual site,
verify behavior and provide entry point and evidence.
```

### Improve existing HTML

```text
Use ProductHero /import then /improve.
Inspect source, screens, roles, rules and tests. Preserve approved baseline.
Implement this approved change: [requirement or change ID].
Minimum scoped edits, test-first for behavior, impacted regression.
Return updated HTML and actual results. No unrelated redesign or publish.
```

### Fix a workflow

```text
Use ProductHero /debug and /tdd.
Reproduce [issue] with correct role, fixture and steps.
Separate app defect, harness issue, environment blocker and ambiguity.
Find supported root cause, observe valid failing test, implement smallest
fix and verify original and protected behavior.
```

### Read-only review

```text
Use ProductHero /critique and /ui-audit in Operate mode.
Assess requirement coverage, workflows, controls, hierarchy, accessibility,
responsive behavior, themes and errors. Prioritize evidence-backed findings.
Do not edit source, tests or baseline.
```

### Public landing page

```text
Use ProductHero /website.
Audience: [buyer]. Offer: [verified offering]. Action: [demo request].
Use approved brand and evidence; no fake testimonials or claims.
Propose structure; implement approved static HTML; verify responsive
navigation and honest form behavior.
```

### Research or experiment

Use /research for named external fact, /viability for investment decision, /experiment for disposable runnable test of one uncertainty. No automatic build authorization. See [commercial](commercial/README.md) and [experiment](workflows/04-prototype-experiment.md).

### Deliver/resume

```text
Use ProductHero /verify and /walkthrough.
Run fresh relevant checks on final candidate. Return actual HTML entry
point, launch steps, coverage, test evidence, limitations and next action.
Do not publish without approval.
```

/status continues a project; /handoff only transfers work.

## Product structure and final output

Use [starter](starter/) selectively for new products, not over existing apps. Typical structure:

```text
product/
  site/
    index.html
    assets/             # local CSS, JS, images
  spec/                 # requirements, rules, workflow, traceability
  design-system/        # master, tokens, components
  tests/                # behavioral regression
  research/             # conditional
  commercial/           # conditional
```

Small single-file HTML is acceptable when suitable/requested. For multi-file site, from product root:

```bash
python3 -m http.server 8000 --directory site
```

Open http://localhost:8000/ if permitted. Serve only reviewed synthetic site. Existing projects may have different launch commands. Do not claim direct-file/offline support without checking.

For substantial new products provide relevant BRD, PRD, SRS, rules/roles/states, design master, backlog, tests, RTM and walkthrough; small changes update impacted records only. [Output contract](references/output-contract.md). Main deliverable is HTML, supporting artifacts serve correctness and handoff.

## Domain and design

ProductHero uses domain knowledge to choose the correct business workflows, controls, terminology, screen patterns and acceptance tests. It does not apply the same generic dashboard to every product. The goal is a working static HTML application that reflects the approved requirements.

### How to select and combine packs

ProductHero has **28 industry packs, 12 BFSI specialist overlays, 20 Fund Administration overlays and 16 reusable business modules** — 76 selectively loaded local references, not separate skills or completed applications. Use the [full catalogue](domains/README.md) and [composition procedure](references/domain-composition.md). The six lifecycle modules remain unchanged.

Choose a primary domain, optional additional domains, applicable BFSI and Fund Administration overlays and only the horizontal business modules needed by the approved requirements. Ordinary language is sufficient; IDs make selection repeatable. Overlapping guidance is reconciled in one canonical requirements/rules register; no pack automatically authorizes scope expansion.

#### All 28 primary domains

| ID | Domain | Typical prototype scope | Starting mode / direction |
|---|---|---|---|
| DOM-01 | [BFSI](domains/bfsi.md) | Banking, onboarding, KYC/AML, lending, deposits, payments, collections and audit | Operate / Controlled workflow |
| DOM-02 | [Private Equity & VC](domains/private-equity.md) | Commitments, closings, capital calls, equalization, distributions and reconciliation | Operate / Ledger clarity |
| DOM-03 | [Hedge Funds](domains/hedge-funds.md) | Dealing, share classes, subscriptions/redemptions, NAV, fees and valuation | Operate / Portfolio lens |
| DOM-04 | [Vision AI](domains/vision-ai.md) | Camera/site setup, video events, SOP monitoring, incident review and health | Operate / Signal room |
| DOM-05 | [General](domains/general.md) | Custom SaaS, portals, workflows, administration and reporting | Operate / Guided setup |
| DOM-06 | [Insurance](domains/insurance.md) | Policy administration, underwriting, renewals, claims and review | Operate / Controlled workflow |
| DOM-07 | [Retail & E-commerce](domains/retail-ecommerce.md) | Catalogue, inventory, pricing, orders, fulfillment and returns | Operate / Local commerce |
| DOM-08 | [Education & EdTech](domains/education-edtech.md) | Enrollment, lessons, learning assessments and certification | Read / Editorial field guide |
| DOM-09 | [Manufacturing](domains/manufacturing.md) | BOM, work orders, production, quality, rework and traceability | Operate / Controlled workflow |
| DOM-10 | [Logistics & Supply Chain](domains/logistics-supply-chain.md) | Warehouse, pick/pack, dispatch, delivery and custody | Operate / Signal room |
| DOM-11 | [Healthcare](domains/healthcare.md) | Patient registration, scheduling, encounter administration and authorized review | Operate / Controlled workflow |
| DOM-12 | [Real Estate & Construction](domains/real-estate-construction.md) | Property, leases, construction, milestones and variations | Operate / Portfolio lens |
| DOM-13 | [Agriculture & AgriTech](domains/agriculture-agritech.md) | Member/produce procurement, weighing, grading and settlement | Operate / Branch desk |
| DOM-14 | [Government & Public Services](domains/government-public-services.md) | Citizen intake, eligibility, evidence review, issuance and appeals | Operate / Guided setup |
| DOM-15 | [Hospitality & Travel](domains/hospitality-travel.md) | Reservations, capacity, guest service, cancellation and settlement | Operate / Guided setup |
| DOM-16 | [Fund Administration](domains/fund-administration.md) | Fund/entity setup, investor administration, capital activity, accounting, valuation and reporting | Operate / Ledger clarity |
| DOM-17 | [Cybersecurity](domains/cybersecurity.md) | SOC alerts, triage, incident investigation, approved response and closure | Operate / Signal room |
| DOM-18 | [Telecommunications](domains/telecommunications.md) | Subscriber onboarding, plans, provisioning, usage, billing and support | Operate / Signal room |
| DOM-19 | [Energy & Utilities](domains/energy-utilities.md) | Service points, meter readings, tariff, billing, exceptions and field service | Operate / Signal room |
| DOM-20 | [LegalTech](domains/legaltech.md) | Matter intake, conflicts, contract/document review, obligations and retention | Operate / Evidence notebook |
| DOM-21 | [Pharma & Life Sciences](domains/pharma-life-sciences.md) | Study/sample/batch tracking, quality review, deviations and CAPA | Operate / Controlled workflow |
| DOM-22 | [Automotive](domains/automotive.md) | Vehicle intake, booking, job cards, parts, warranty and handover | Operate / Branch desk |
| DOM-23 | [Media & Entertainment](domains/media-entertainment.md) | Content intake, editorial review, rights, scheduling and publication | Operate / Editorial spotlight |
| DOM-24 | [IT Operations](domains/it-operations.md) | Service health, incidents, change approval, recovery and postmortem | Operate / Signal room |
| DOM-25 | [Environmental & ESG](domains/environmental-esg.md) | Metric definitions, activity data, emissions calculations, evidence and disclosure | Operate / Portfolio lens |
| DOM-26 | [Nonprofit & NGO](domains/nonprofit-ngo.md) | Donations, grant restrictions, programme activity, beneficiary privacy and reporting | Operate / Controlled workflow |
| DOM-27 | [Professional Services](domains/professional-services.md) | Engagements, resource planning, timesheets, delivery and invoicing | Operate / Ledger clarity |
| DOM-28 | [Food & Beverage](domains/food-beverage.md) | Menu/orders, kitchen status, ingredients, lot traceability and shift reconciliation | Operate / Local commerce |

#### All 20 Fund Administration specialist overlays

Use DOM-16 for shared administrator workflows, adding DOM-02 (PE) and/or DOM-03 (HF) when relevant. Selecting an FA overlay includes its parent DOM-16. The terminal questionnaire offers fund overlays for fund-related domain selections.

| ID | Overlay | Typical prototype scope |
|---|---|---|
| FA-01 | [Fund setup](domains/fund-administration/fund-setup.md) | Fund house/entity, fund/class setup and approvals |
| FA-02 | [Investor relations](domains/fund-administration/investor-relations.md) | Prospects, communications, invitations and investor service |
| FA-03 | [Investor onboarding](domains/fund-administration/investor-onboarding.md) | Subscription documents, KYC/AML, eligibility and admission |
| FA-04 | [Transfer agency](domains/fund-administration/transfer-agency.md) | Registers, holdings, transfers and reconciliation |
| FA-05 | [Commitments & closings](domains/fund-administration/commitments-closings.md) | Commitment records, initial/subsequent/rolling closings and admission |
| FA-06 | [Capital calls](domains/fund-administration/capital-calls.md) | Allocation, approval, scheduling, notices, receipts and defaults |
| FA-07 | [Equalization & rebalancing](domains/fund-administration/equalization-rebalancing.md) | Late-admission catch-up, principal/interest, waiver and rebalancing |
| FA-08 | [Distributions](domains/fund-administration/distributions.md) | Allocations, approved waterfalls, notices and reconciliation |
| FA-09 | [Subscriptions & redemptions](domains/fund-administration/subscriptions-redemptions.md) | Dealing windows, units, eligibility, gates/lockups and settlement |
| FA-10 | [Fund accounting](domains/fund-administration/fund-accounting.md) | Journals, chart of accounts, period close and accounting source |
| FA-11 | [NAV & valuation](domains/fund-administration/nav-valuation.md) | Price sources, NAV calculation, review, publication and restatement |
| FA-12 | [Fees & expenses](domains/fund-administration/fees-expenses.md) | Management/performance fees, accruals, allocations and carry |
| FA-13 | [Treasury & cash](domains/fund-administration/treasury-cash.md) | Cash positions, payment approvals, settlement and bank reconciliation |
| FA-14 | [Portfolio administration](domains/fund-administration/portfolio-administration.md) | Investments, transactions, positions, corporate actions and valuation |
| FA-15 | [Reconciliation](domains/fund-administration/reconciliation.md) | Matching, breaks, tolerances, adjustments and resolution |
| FA-16 | [Regulatory compliance](domains/fund-administration/regulatory-compliance.md) | Applicable obligations, evidence, review, reporting and remediation |
| FA-17 | [Reporting](domains/fund-administration/reporting.md) | Period/source selection, statements, review and publication |
| FA-18 | [Document management](domains/fund-administration/document-management.md) | Versioning, approvals, issue/share, access and retention |
| FA-19 | [Integration](domains/fund-administration/integration.md) | Source mapping, synthetic imports, idempotency and reconciliation |
| FA-20 | [Fund operations oversight](domains/fund-administration/operations-oversight.md) | Task/checklist ownership, SLA, approvals, evidence and escalation |

Opera-style example:

```bash
python3 scripts/select_packs.py select --primary DOM-16 \
  --domain DOM-02 --domain DOM-03 --fund FA-03 --fund FA-06 \
  --fund FA-07 --fund FA-19 --business BIZ-03 --business BIZ-16
```

Keep actual fund-specific capital-call, closing, equalization, NAV and accounting rules separate; confirm them against fund documents and SME examples. Integration overlays do not establish vendor API capabilities.

#### Example combinations for additional industries

| Prototype | Domain(s) | Business modules |
|---|---|---|
| Security operations centre | DOM-17 + DOM-24 when IT service operations apply | BIZ-07, BIZ-10, BIZ-12, BIZ-16 |
| Telecom provisioning and billing | DOM-18 | BIZ-03, BIZ-08 |
| Utility metering and billing | DOM-19 | BIZ-03, BIZ-11, BIZ-12 |
| Contract and matter management | DOM-20 | BIZ-09, BIZ-10, BIZ-16 |
| Laboratory quality workflow | DOM-21 | BIZ-07, BIZ-09 |
| Vehicle service centre | DOM-22 | BIZ-05, BIZ-12, BIZ-15 |
| Editorial publishing platform | DOM-23 | BIZ-09, BIZ-14 |
| IT service desk | DOM-24 | BIZ-08, BIZ-12, BIZ-16 |
| ESG reporting | DOM-25 | BIZ-07, BIZ-11 |
| Grant management | DOM-26 | BIZ-03, BIZ-07 |
| Consulting engagement management | DOM-27 | BIZ-03, BIZ-06 |
| Restaurant POS and kitchen operations | DOM-28 | BIZ-04, BIZ-05, BIZ-03 |

The terminal questionnaire already reads the catalogue dynamically; select any of the 28 domains by number, name or stable ID. From the skill root:

```bash
python3 scripts/configure.py
python3 scripts/select_packs.py select --primary DOM-17 --domain DOM-24 --business BIZ-08 --business BIZ-16
```

In Codex: `$producthero` followed by "Build a synthetic security incident management prototype using Cybersecurity and IT Operations. Confirm the incident severity policy and approved response workflow. Reuse work queues and role/state guards; no live monitoring or containment."

#### All 12 BFSI specialist overlays

Selecting any BFSI overlay includes DOM-01 automatically. Confirm actual institution type, product policy and applicable jurisdiction.

| ID | Overlay | Typical prototype scope |
|---|---|---|
| BFSI-01 | [Retail banking](domains/bfsi/retail-banking.md) | Account/customer onboarding, service requests, deposits and controls |
| BFSI-02 | [NBFC lending](domains/bfsi/nbfc-lending.md) | Loan origination, credit decisions, servicing, collections and recovery |
| BFSI-03 | [Gold loans](domains/bfsi/gold-loans.md) | Appraisal, purity/deductions, LTV, custody, stock and loan exceptions |
| BFSI-04 | [Microfinance](domains/bfsi/microfinance.md) | Group/individual lending, repayments, collection and delinquency |
| BFSI-05 | [Co-operative institutions](domains/bfsi/cooperative-institutions.md) | Membership, shares, deposits, loans and society governance |
| BFSI-06 | [Digital payments](domains/bfsi/digital-payments.md) | Payment initiation, settlement, failures, reversals and reconciliation |
| BFSI-07 | [Wealth management](domains/bfsi/wealth-management.md) | Client onboarding, suitability, portfolio and investment servicing |
| BFSI-08 | [Trade finance](domains/bfsi/trade-finance.md) | Trade instruments, documentary checks, amendments and settlement |
| BFSI-09 | [Regulatory technology](domains/bfsi/regulatory-technology.md) | Obligation tracking, compliance workflows, reporting and remediation |
| BFSI-10 | [Risk management](domains/bfsi/risk-management.md) | Risk identification, assessment, controls, monitoring and escalation |
| BFSI-11 | [Financial audit](domains/bfsi/financial-audit.md) | Audit planning, testing, evidence, findings, ATR and closure |
| BFSI-12 | [Treasury](domains/bfsi/treasury.md) | Liquidity, cash, funding, limits, positions and reconciliation |

#### All 16 cross-domain business modules

Combine these with any primary domain. They supply reusable discovery, workflow, rules, screen, exception and test guidance, not finished CRM/ERP or other business applications.

| ID | Module | Typical prototype scope |
|---|---|---|
| BIZ-01 | [CRM & Sales](business-modules/crm-sales.md) | Leads, opportunities, activities, pipeline and sales handoff |
| BIZ-02 | [HRMS](business-modules/hrms.md) | Employee records, onboarding, leave, attendance and approvals |
| BIZ-03 | [ERP & Accounting](business-modules/erp-accounting.md) | Accounts, journals, invoices, payments and reconciliation |
| BIZ-04 | [Procurement](business-modules/procurement.md) | Requisitions, quotations, orders, receiving and approval |
| BIZ-05 | [Inventory](business-modules/inventory.md) | Stock, locations, movements, counts and adjustments |
| BIZ-06 | [Project Management](business-modules/project-management.md) | Projects, milestones, tasks, resources, risks and dependencies |
| BIZ-07 | [Audit & Compliance](business-modules/audit-compliance.md) | Controls, audits, findings, evidence, remediation and closure |
| BIZ-08 | [Service Management](business-modules/service-management.md) | Service requests, incidents, assignment, SLA and resolution |
| BIZ-09 | [Document Management](business-modules/document-management.md) | Document metadata, versions, review, access and retention |
| BIZ-10 | [Identity & Access](business-modules/identity-access.md) | Users, roles, permissions, access requests and review |
| BIZ-11 | [Analytics & BI](business-modules/analytics-bi.md) | Metrics, data definitions, filters, drilldowns and reports |
| BIZ-12 | [Asset Management](business-modules/asset-management.md) | Asset register, assignment, lifecycle, maintenance and disposal |
| BIZ-13 | [Learning Management](business-modules/learning-management.md) | Courses, learning paths, assessments and completion |
| BIZ-14 | [Customer Engagement](business-modules/customer-engagement.md) | Customer communication, campaigns, interactions and consent |
| BIZ-15 | [Booking & Scheduling](business-modules/booking-scheduling.md) | Availability, reservations, conflict handling and cancellation |
| BIZ-16 | [Workflow Automation](business-modules/workflow-automation.md) | States, transitions, assignment, guard conditions and escalation |

### Interactive prompt builder (terminal)

The graphical builder shown in a ChatGPT response is not part of the terminal or README. ProductHero supports two local ways to configure a project.

**Recommended: ask ProductHero directly inside Codex.** Open the product workspace and type:

```text
$producthero

Start a new project. Ask me the missing configuration and requirement
questions one at a time in this terminal. Show numbered options where
useful; accept plain language. Reuse answers from existing files.
```

ProductHero asks for product/task, primary and optional additional domains, applicable BFSI and Fund Administration overlays, business modules, design mode, colour palette/custom approved brand and material requirements. The questionnaire selects the palette for build/improve tasks (not read-only review); design direction, appearance and motion decisions can be supplied in the conversation. It should not repeat information already provided or force an interview for an approved small change.

**Optional: standalone terminal questionnaire.** From any folder, run (adjust the path for your installation):

```bash
python3 ~/.agents/skills/producthero/scripts/configure.py
```

Choose numbered options or exact IDs/names, comma-separated for multiple selections. Press Enter to skip optional selections or use a displayed default. The questionnaire reads the installed catalogue, automatically includes the BFSI or Fund Administration parent when needed and prints a copy-ready prompt. Copy the prompt into Codex in your **product workspace**. It does not invoke Codex, write files, approve scope or build the application itself. Ctrl+C cancels. No GUI, new dependency or external skill is required.

Example: primary Hedge Funds (DOM-03), business modules Audit & Compliance (BIZ-07), Workflow Automation (BIZ-16), Analytics & BI (BIZ-11), automatic design. Leave BFSI overlays blank unless a financial-institution workflow specifically requires them.

### Copy-ready configuration

Open the product repository (not the skill repository) in Codex:

```text
$producthero

Build the approved requirements as an interactive static HTML application.
Product: [name]
Primary domain: [name or DOM-ID]
Additional domains: [only if applicable]
BFSI overlays: [if applicable]
Fund Administration overlays: [if applicable]
Business modules: [required modules only]
Design: choose mode/direction per task; preserve approved tokens.
Colour palette: automatic/preserve, named preset or approved custom brand.
Appearance: Light, Black & White and Dark for application prototypes.
Motion: simplest task-appropriate M0–M3.
Scope: [roles, main journeys, exceptions, approved rules, exclusions]

Load only selected domain/business references and relevant lifecycle modules.
Ask only material gaps. Reuse existing UI kit markup, local CSS and scoped
handlers. Implement working approved interactions with synthetic data.
Deliver runnable HTML, three application themes, traceability, actual
test evidence and limitations. No external AI skills or auto-publication.
```

| Product | Domain(s) | Overlays | Business modules |
|---|---|---|---|
| NBFC Internal Audit | DOM-01 | BFSI-11; BFSI-03 only for gold appraisal | BIZ-07, BIZ-16, BIZ-11 |
| PE/HF fund administration | DOM-16 + DOM-02 + DOM-03 | Select applicable FA overlays, e.g. FA-03, FA-06, FA-07, FA-19 | BIZ-03, BIZ-09, BIZ-16 |
| Branch camera monitoring | DOM-04 + DOM-01 | BFSI-03 if gold custody in scope | BIZ-12, BIZ-07 |
| Learning platform | DOM-08 | None by default | BIZ-13, BIZ-14 |
| FPO procurement | DOM-13 | None by default | BIZ-04, BIZ-05, BIZ-03 |
| Retail online store | DOM-07 | None | BIZ-01, BIZ-05, BIZ-08 |
| Healthcare appointments | DOM-11 | None | BIZ-15, BIZ-10 |
| Factory operations | DOM-09 | None | BIZ-12, BIZ-05, BIZ-04 |

For example: "Build an FPO produce procurement and member settlement prototype. Use Agriculture plus Procurement, Inventory and Accounting. Confirm grading, weights, price and settlement rules before implementation. Reuse the work queue, form and reconciliation patterns."

### Optional local selection utility

From the skill root:

```bash
python3 scripts/select_packs.py list
python3 scripts/select_packs.py check
python3 scripts/select_packs.py select --primary DOM-01 \
  --bfsi BFSI-11 --business BIZ-07 \
  --business BIZ-16 --business BIZ-11
```

The output is JSON listing selected IDs, local reference paths, design suggestions and deduplicated existing UI component IDs. It includes the BFSI or Fund Administration parent when needed and rejects unknown or wrong-kind IDs. It does not write a project, load all pack contents, approve scope or build an application. Record selected IDs/rationale with the product's requirements; pass approved requirements to the build workflow. Skip this step for routine small edits.


### 1. Domain intelligence packs

The following examples illustrate selected high-detail domain guidance. The complete tables above cover all 76 packs. Load relevant original or new packs only when requirements call for them. Each pack supplies discovery questions, rule-modeling guidance, personas, scenario families, research starting points, screen archetypes and design considerations. These are guidance, not pre-approved business policies or complete ready-made applications.

| Domain | Typical prototype scope | Primary screen patterns |
|---|---|---|
| [BFSI](domains/bfsi.md) | Customer onboarding, KYC/CKYC/AML, lending, deposits, gold loans, collections, payments and internal audit | Branch work queue, loan application, appraisal, maker-checker review, audit evidence and ATR |
| [Private equity / VC](domains/private-equity.md) | Fund setup, investor commitments, closings, capital calls, equalization, rebalancing, distributions and reconciliation | Fund workspace, investor register, closing comparison, capital-call builder and investor-level ledger |
| [Hedge funds](domains/hedge-funds.md) | Share classes/series, subscriptions, redemptions, NAV, valuation, fees, exposure and reconciliation | NAV workbench, dealing queue, valuation exception, fee review and exposure dashboard |
| [Vision AI](domains/vision-ai.md) | Camera/site setup, surveillance events, human review, SOP monitoring and device health | Command center, camera grid, event timeline, incident queue and placement lab |
| [General / cross-domain](domains/general.md) | Custom workflows, SaaS tools, portals, administration, reporting and other products | Task queue, wizard, case workspace, portal or dashboard selected by user job |

#### BFSI

- **Users:** Customer, branch officer, appraiser, credit officer, reviewer, auditor, compliance and head-office staff.
- **Confirm first:** Institution type and jurisdiction, actual product policy, CBS/LOS/LMS dependencies, identity and consent rules, underwriting, interest and fees, repayment, LTV/purity/deductions, DPD, approvals, escalation and reporting applicability.
- **Design:** Compact readable operational tables, visible ownership and SLA, masked identifiers, approval context, evidence and audit history. A denied action must explain the relevant rule without disclosing sensitive information.
- **Test:** Invalid KYC, duplicate application, stale gold rate, rounding, partial payment, overdue transition, prohibited role action, audit evidence and rejected ATR.
- **Reuse:** PH-104 searchable queue, PH-105 validated form, PH-108 maker-checker review and PH-109 evidence/ATR.

#### Private equity and VC

- **Users:** GP, LP, fund manager, administrator, accountant, reviewer and investor relations.
- **Confirm first:** Fund structure, domicile, currency, LPA and side letters, commitment, closing/equalization method, allocation basis, fee policy, defaults, catch-up interest and waivers, transfers, distributions and rounding.
- **Design:** Keep fund, investor, closing, commitment, effective date, currency, period, calculation basis and source document visible. Provide investor-level calculation and reconciliation detail.
- **Test:** New LP after first call, oversubscription, late/defaulted contributions, catch-up charged or waived, rounding residual, rebalancing, distribution waterfall and accounting reconciliation.
- **Reuse:** PH-110 capital call summary, PH-111 reconciliation table and common review/form patterns. The supplied figures are synthetic presentation fixtures, not a fund calculation engine.

#### Hedge funds

- **Users:** Investor, transfer agent, fund accountant, portfolio manager, risk manager and NAV reviewer.
- **Confirm first:** Fund/share-class/series structure, dealing calendar and cut-offs, valuation source, FX, subscriptions/redemptions, gates and lockups, fee crystallization, high-water marks, hurdles and liquidity policy.
- **Design:** Display NAV date, share class/series, price source, FX rate, cut-off time zone, valuation status, approval and restatement history. Do not apply private-equity commitment or capital-call rules by default.
- **Test:** Late dealing, partial redemption, gate, price restatement, high-water-mark recovery, FX rounding, illiquid valuation, fee crystallization and NAV sign-off.
- **Reuse:** PH-104 searchable queue and PH-111 reconciliation markup; model hedge-fund calculations and state transitions separately from the approved governing documents.

#### Vision AI and computer vision

- **Users:** Operator, installer, branch manager, incident reviewer, AI engineer and privacy/admin roles.
- **Confirm first:** Physical site, camera/lens/FOV, mounting, occlusion, lighting, NVR/RTSP/ONVIF, event definition, confidence/uncertainty, escalation, human review, latency, hardware, privacy and retention.
- **Design:** Prioritized event queue, camera identity and health, timestamp, model/version, evidence availability, confidence and human review status. Separate observed events from inferred intent.
- **Test:** Disconnect, occlusion, missed/duplicate alert, false positive, timestamp skew, escalation delay, evidence expiry and recovery. Live-model accuracy, latency and hardware performance require separate measured field validation.
- **Reuse:** PH-112 camera health/event review, PH-113 incident review, and common queue/feedback patterns. Static HTML may simulate video and events; it cannot establish live AI inference.

#### Fund Administration

- **Users:** Fund house staff, fund managers, investors, transfer agents, fund accountants and reviewers.
- **Confirm first:** Fund/entity/class/series scope, governing documents and side letters, investor eligibility, accounting source per fund, approvals, effective dates, calculation methods and data lineage. Combine PE/HF packs only when applicable; fund types do not share a universal calculation or dealing rule.
- **Design:** Fund switcher, fund workspace, investor register, approval queue, capital activity and reconciliation with visible fund/investor scope, currency, source, effective date and status.
- **Test:** Cross-fund simulated access restriction, late admissions and approved equalization method, invalid capital call, stale valuation, transaction/report discrepancy, rejected approvals and reconciliation. Verify actual rule examples with an authorized owner.
- **Reuse:** PH-104, PH-108, PH-110 and PH-111; the twenty FA overlays provide distinct rule/exception guidance, not a production accounting engine.

#### General and cross-domain products

Identify the industry, actor, task, source system, workflow, terminology, data, constraints and authoritative policies. Choose a layout by the user's job rather than industry fashion. Model happy paths, exceptions, restricted actions, data integrity, retry, audit, accessibility and recovery.

Multiple packs may apply to a product. For example, an NBFC surveillance workflow can use BFSI for custody/approval requirements and Vision AI for camera health and event review. Resolve conflicts according to the actual approved rules; never assume rules from one domain transfer to another.

For every applicable domain, preserve a glossary, rule/exception register, role matrix, decision tables, synthetic fixtures, expected outcomes, source ledger and expert validation checklist where in scope. Confirm jurisdiction, contract precedence and effective dates before treating a regulation or rule as verified. Research starting points in the packs are not evidence of current compliance.

### 2. Design operating modes

Select the mode per page, workflow or component, not for the entire company.

| Mode | User's objective | Recommended composition | Example |
|---|---|---|---|
| Persuade | Decide and act | Clear offer, real evidence, primary action, responsive sections | Product landing page |
| Operate | Complete a task accurately | Work queue, forms, tables, review panels, explicit states and recovery | Audit workbench or fund administration |
| Read | Understand information | Contents, hierarchy, readable text, examples and accessible tables | Training, reports, documentation |
| Experience | Explore an artifact | Main demonstration, contextual controls, meaningful interaction and fallback | Camera placement lab or product walkthrough |

Use [native design studio](references/native-design.md) for scoped design actions, [design intelligence](references/design-intelligence.md) for task and data-driven selection, and [design engineering](references/design-engineering.md) for substantial screen composition. The UI library supplies consistent implementation; it does not choose business rules or information architecture.

### 3. Eighteen native design directions

Use an approved existing design system first. When the direction is genuinely open, compare up to three suitable options from the [design directions catalogue](references/design-directions-catalog.md).

| Direction | Best suited to | Starting layout |
|---|---|---|
| Ledger clarity | Financial review/reconciliation | Dense table, variance, detail drawer |
| Controlled workflow | Audit, compliance, approvals | Queue, evidence, decision and history |
| Branch desk | Customer servicing | Search-first workspace, identity summary, task panels |
| Signal room | Vision AI and monitoring | Priority events, camera/detail area, timeline |
| Portfolio lens | Fund and analytical reporting | Period/currency header, comparison chart, reconciliation |
| Guided setup | Onboarding and configuration | Steps, progress, validation, review |
| Product proof | Enterprise SaaS marketing | Outcome, real product view, proof, demo action |
| Service confidence | Professional services | Problem, credentials, process, contact |
| Local commerce | Physical offering | Authentic material, decision details, purchase/visit action |
| Editorial field guide | Training and reporting | Contents, examples, references, review questions |
| Evidence notebook | Research and decision review | Evidence list, provenance, comparison, decision log |
| Interactive showcase | Product demo | Main artifact, controls, explanation and fallback |
| Narrative sequence | Persuade/Read: explain a process or proposition | Intro, ordered evidence stages, summary, CTA; optional user-controlled progression |
| Editorial spotlight | Persuade/Read: brand, portfolio, feature story | Typographic lead, asymmetric editorial grid, deliberate image and text rhythm |
| Transformation lens | Persuade/Experience: comparison or change | Accessible before/after panels or labelled range control, evidence and conclusion |
| Interactive product bench | Experience/Persuade: configuration and comparison | Product view, option controls, contextual specifications, summary and reset |
| Spatial walkthrough | Experience: physical layout or training | Overview, selectable stations, detail view, next/previous and static alternative |
| Technical concept story | Persuade: AI, industrial or technical solution | Plain-language proposition, schematic progression, evidence, use case and CTA |

Selection uses heuristic task fit (25%), clarity (20%), accessibility (20%), consistency (15%), responsive fit (10%) and performance (10%). These are design decision aids, not measured usability scores. Avoid random theme changes or unnecessary design alternatives for approved applications.

### Expressive websites and interactive showcases

For a new public website or product demonstration, use the [expressive design method](references/expressive-design.md). Choose a coherent visual thesis, section storyboard, typography, responsive hierarchy, purposeful interactions and accessible fallback. Six original creative directions extend the twelve existing directions. M0 static, M1 CSS feedback, M2 user-controlled HTML/CSS/JS interaction, M3 advanced media/spatial only when needed and approved. No forced motion on enterprise workflows; no external AI skill or vendor template copy. See the [SmartDuke reference comparison](research/smartduke-design-review.md).

From your product workspace in Codex:

```text
$producthero

Design and build a distinctive public landing page for [product].
Audience: [buyer/user]. Primary action: [approved action].
Use original art direction, truthful proof and an accessible section storyboard.
Compare up to three materially distinct native directions if the direction is open.
Choose the simplest purposeful motion; provide static/reduced-motion,
keyboard and touch alternatives. Use local HTML, CSS and JavaScript.
Preserve approved brand and existing product functions. Ask only material gaps.
Build the real page and verify responsive behavior and actual interactions.
Do not copy vendor templates or add a framework/library without approval.
```

For a product demo ask for a "showcase" with explicit controls, visible state, reset, and a textual/static alternative. For an existing enterprise application ask for scoped UI/UX improvements in Operate mode; do not convert it into a marketing layout. Conversational aliases: /art-direction, /motion-plan, /showcase. Design-only or critique requests do not authorize edits.

### 4. Consistent UI foundation and reuse

New application prototypes prefer the local [ProductHero UI kit](ui-kit/README.md): daisyUI + locally compiled Tailwind CSS + semantic HTML5 + vanilla JavaScript. Existing applications retain their approved stack and tokens unless migration is authorized. Select and reuse registered markup before generating bespoke components.

| Pattern group | Registered component IDs |
|---|---|
| Application shell and themes | PH-101, PH-102 |
| Metrics, queue, forms, dialogs and feedback | PH-103–PH-107 |
| BFSI approval and evidence | PH-108, PH-109 |
| Fund summary and reconciliation | PH-110, PH-111 |
| Vision AI camera/event and incident review | PH-112, PH-113 |

See the [component registry](ui-kit/components.json) and [workbench](ui-kit/site/index.html). These are 13 existing example patterns, not a complete library of every domain-specific screen. Other archetypes above are design guidance; implement missing behavior only against approved requirements. Adapt the relevant handlers and namespaced IDs to each product. No runtime CDN or external AI skill calls.

From the ProductHero root, for example:

```bash
python3 ui-kit/scripts/reuse.py list
python3 ui-kit/scripts/reuse.py extract PH-108
```

The example can be reused verbatim as markup, with product-specific approved behavior wired and tested separately. Compiled daisyUI CSS and browser validation remain pending in the current candidate; the included original fallback is not compiled daisyUI.

### 5. Themes, components and design quality

Follow the [enterprise UI standard](references/DESIGN.md) and [design-system governance](references/design-system-governance.md).

| Theme | Foundation |
|---|---|
| Light | Neutral light canvas, white surfaces, dark ink, restrained brand accent |
| Black & White (`mono`) | Grayscale only, status communicated by text/icons/borders as well as contrast |
| Dark | Dark neutral/navy canvas, differentiated surfaces and readable semantic accents |

All application themes must preserve identical controls, permissions, navigation, form values, filters, selections and workflow state. Use semantic tokens, consistent typography and spacing, visible focus, tabular numerals, clear primary actions, responsive tables and restrained motion. Do not sacrifice necessary information density for decorative whitespace.

For new products or substantial redesign, maintain the approved design master, tokens, component contracts and relevant screen overrides. Cover applicable default, focus, disabled, loading, empty, error, partial, conflict, offline, denied and success states. Verify with [design review checklist](references/design-review-checklist.md), [verification module](modules/05-verify.md) and actual browser/task tests. Static lint or a polished visual does not prove accessibility conformance or functional correctness.

### 6. Example: requirements to reusable HTML

```text
$producthero

Build the approved [product/workflow] as interactive static HTML.
Domain: [any of the 28 primary domains; add relevant overlays and business modules].
Users and roles: [actors and permissions].
Requirements and policy sources: [files or approved rules].
Primary task: [what the user must complete].
Design mode: choose based on the task; preserve approved tokens.

Load only relevant domain and design references. Map approved rules to
screens, component IDs, states and tests. Reuse the local UI kit before
creating new markup. Implement working interactions and synthetic fixtures.
Preserve Light, Black & White and Dark application theme parity.
Verify actual workflows, exceptions and prohibited actions.
Return the runnable HTML, launch steps, coverage and test evidence.
Do not invent business policy, claim live integrations or invoke external skills.
```

For example, an internal audit prototype can use Controlled workflow + Operate with a searchable assignment queue, maker-checker review, evidence and ATR. The actual audit roles, priority, deadlines and closure rules must come from approved requirements. This is a suggested composition, not a predefined audit policy.

## Complete feature inventory

The [capability registry](capabilities/registry.json) is the canonical inventory: 76 pack-associated contracts plus the following 54 shared contracts. A registered contract is not evidence that all behavior has passed. Every domain and module is described in the catalogue above; all shared contracts are linked below. Read only the applicable references during development.

<details>
<summary>All 54 shared capabilities — ID, feature and contract</summary>

| ID | Feature / source | Scope and obligation |
|---|---|---|
| CAP-001 | [Intent routing](references/agent-workflow-routing.md) | Select a workflow from the user's situation, not just an alias; respect read-only and stop at requested outcome. |
| CAP-002 | [Guided discovery](workflows/01-grill-me.md) | Ask bounded high-value questions, reuse answers and stop when material decisions are clear. |
| CAP-003 | [Decision mapping](workflows/02-wayfinder.md) | Keep multi-session destination, decisions, fog and out-of-scope separate from implementation. |
| CAP-004 | [Stakeholder questionnaire](workflows/05-to-questionnaire.md) | Ask atomic questions of one fact owner, mark unknowns and never invent answers. |
| CAP-005 | [Business requirements and traceability](modules/01-requirements.md) | Model actors, workflows, states, exceptions, rules, permissions, fields, stable IDs and observable acceptance. |
| CAP-006 | [Product and project management](references/operating-model.md) | Maintain outcome measures, approved scope, decision statuses, critical path, milestones, risks and ownership; coach trade-offs. |
| CAP-007 | [Specialist responsibility contracts](references/specialists.md) | Preserve nineteen roles with actions, outputs and exit criteria; load only relevant roles; no external agents. |
| CAP-008 | [Bounded research](workflows/03-research.md) | Use primary sources, jurisdiction, effective dates, confidence, freshness and stop condition; no fabricated evidence or recursive delegation. |
| CAP-009 | [Market and product strategy](references/operating-model.md) | Compare alternatives, competitors, verified claims and build/buy/partner/no-change; identify differentiation and strategic fit. |
| CAP-010 | [Customer discovery and viability](commercial/references/commercial-method.md) | Separate problem, demand, solution, commercial and strategic validity; collect recent actual behavior and disconfirming evidence; critical gates override scores. |
| CAP-011 | [Market sizing and pricing](commercial/references/commercial-method.md) | Use bottom-up TAM/SAM/SOM, geography and units; distinguish actual/list/hypothetical prices and willingness-to-pay evidence. |
| CAP-012 | [Economics and prioritization](commercial/README.md) | Use transparent cost, margin, CAC, payback, ROI and scenario logic; do not trade away mandatory controls. |
| CAP-018 | [UX discovery and product-aware selection](references/design-intelligence.md) | Assess task frequency/criticality, data type, density, device, risk, brand, accessibility and trade-offs; choose task pattern before library. |
| CAP-019 | [Design directions and composition](references/design-engineering.md) | Use meaningful distinct alternatives when open, four surface modes, composition spec and state coverage; avoid unnecessary variants. |
| CAP-020 | [Design system and theme governance](references/design-system-governance.md) | Use canonical three-layer tokens, component contracts, controlled overrides, grayscale mono and theme state parity. |
| CAP-021 | [Website craft](references/native-design.md) | Use persuasive, evidence-backed composition, meaningful CTA, approved assets and responsive behavior; no fake proof. |
| CAP-022 | [UX refinement and hardening](references/native-design.md) | Support native focused critique, technical audit, adaptation, copy, performance, component states and error recovery with scoped edits. |
| CAP-023 | [Durable static HTML](modules/04-build-html.md) | Deliver actual runnable HTML with local assets and working approved journeys, not just design or docs. |
| CAP-024 | [Disposable experiments](workflows/04-prototype-experiment.md) | Keep experiment separate from durable prototype, answer one uncertainty and never silently merge throwaway scaffolding. |
| CAP-025 | [UI kit and exact reuse](ui-kit/README.md) | Reuse registered HTML, local CSS, themes and approved library; compile actual pinned daisyUI or disclose original fallback; preserve existing stack. |
| CAP-026 | [Domain reusable patterns](ui-kit/components.json) | Preserve common, BFSI, fund administration and Vision AI pattern registry and synthetic domain examples; no production-policy inference. |
| CAP-027 | [Change preservation](references/native-engineering.md) | Inspect baseline, protect user edits and unrelated functionality, use small scoped diffs and retain approved tests. |
| CAP-028 | [TDD and verification discipline](references/native-engineering.md) | Observe valid Red/Green and impacted regression; distinguish harness failures, fresh evidence and minimum implementation. |
| CAP-029 | [Root-cause debugging](references/native-engineering.md) | Reproduce, classify, test falsifiable hypotheses, distinguish actual cause from suspicion and verify original symptom. |
| CAP-030 | [Persona simulation and scenario testing](modules/05-verify.md) | Use deterministic synthetic role/task fixtures, prohibited transitions and recovery; distinguish from human UAT. |
| CAP-031 | [QA and business correctness](references/quality-gates.md) | Trace requirement to actual task assertions, protected regression, permissions, financial boundaries and fresh browser evidence. |
| CAP-032 | [UX and accessibility review](references/quality-gates.md) | Check rendered states, themes, responsive, focus, contrast and zoom; separate static evidence, heuristic judgment and certification. |
| CAP-033 | [Separate review passes](references/specialists.md) | Separate specification and engineering quality, flow/design/accessibility findings; label self-review without authorized local independent reviewer. |
| CAP-034 | [Local scan and evidence honesty](scripts/design_scan.py) | Preserve HTML contracts via local scan; distinguish static, browser, functional and NOT RUN/BLOCKED evidence. |
| CAP-035 | [Documentation and walkthrough](references/output-contract.md) | Deliver HTML, audience-relevant BRD/PRD/SRS, rules, RTM, tests, UAT and walkthrough from canonical data as scoped. |
| CAP-036 | [Release and approval](modules/06-deliver.md) | Mandatory checks, privacy, explicit approval, public synthetic site only and rollback; no automatic merge or deployment. |
| CAP-037 | [Handoff and project memory](workflows/06-handoff.md) | Persist canonical decisions, glossary, evidence and exact next action; redact secrets; handoff only when transferring. |
| CAP-038 | [Learning and coaching](workflows/07-teach.md) | Use high-trust sources, learning records and retrieval checks; no claim of mastery from a lesson. |
| CAP-039 | [Plain-language explanation](workflows/08-wait-what.md) | Invoke wait-what on user cue; explain missing premise using glossary rather than merely shortening. |
| CAP-040 | [Agent-facing instruction quality](workflows/09-writing-for-agents.md) | Apply writing-for-agents automatically when applicable, no-op test, progressive disclosure, one source and behavioral preservation. |
| CAP-041 | [Continuous improvement](references/operating-model.md) | Measure escaped defects, ambiguity, usability friction, rework and component/capability improvement; avoid unsupported savings claims. |
| CAP-042 | [Single native skill and progressive disclosure](SKILL.md) | Keep six modules, load relevant references only, no external skill invocation; proportionate process for simple edits. |
| CAP-043 | [Capability preservation](references/capability-preservation.md) | Compare every stable ID with an independently selected previous registry, record disposition and evidence, require authorized retirement and block unverified release. |
| CAP-082 | [Selective domain and business composition](references/domain-composition.md) | Resolve stable domain, BFSI overlay and business module IDs to only applicable local references; require parent BFSI for overlays, preserve approved existing scope, resolve conflicts with policy owners, deduplicate rules and UI patterns, and deliver runnable HTML with traceability. No automatic load-all or external skill execution. |
| CAP-083 | [Interactive terminal configuration](scripts/configure.py) | For new or materially uncertain prototype scope, ask only missing configuration questions in the terminal conversation or optional interactive local questionnaire. Support numeric/ID selection, optional choices, validated pack dependencies, read-only task boundaries and cancellation without writes; emit a copy-ready prompt without launching an agent or requiring a graphical interface. |
| CAP-105 | [Reusable runtime core](prototype-runtime/lib/core.js) | Reuse validated cloned state, optional local persistence, role/state transition guards, synthetic history, validation, sorting/filtering/pagination and safe CSV/validated JSON utilities; keep policies product-specific and never imply production security. |
| CAP-106 | [Instance-scoped UI behavior](prototype-runtime/lib/components.js) | Reuse independently mounted table, keyboard tabs, disclosure, feedback, download, theme and native confirmation patterns without duplicating component infrastructure; verify actual browser behavior and theme parity. |
| CAP-107 | [Safe project scaffold](scripts/scaffold.py) | Create a new local static HTML starter only in a separate unused workspace; refuse overwrites and stale CSS; use verified local build or explicitly labelled original fallback; no automatic publication; implement approved product scope after scaffolding. |
| CAP-108 | [Original art direction and storyboard](references/expressive-design.md) | Select an original task-appropriate visual thesis, art direction, responsive storyboard and primary action; compare materially distinct directions only when open; protect approved brand and business truth; no vendor template copying. |
| CAP-109 | [Purposeful motion and interactive experience](references/expressive-design.md) | Choose simplest appropriate M0–M3 implementation, explicit user input/state/interrupt/fallback, keyboard/touch equivalence, semantic text, local assets, no new libraries without approval; no scroll hijack or misleading AI simulation. |
| CAP-110 | [Expressive design verification](references/expressive-design.md) | Measure project-specific resource budget and actual browser behavior, verify first-screen action, reduced motion, keyboard/touch, failure and cleanup; preserve prior rules and themes; disclose unrun tests and no unsupported performance claims. |
| CAP-111 | [Native palettes and approved custom brand](references/palette-system.md) | Select original palette independently of appearance, preserve approved existing identity, exact custom overrides validated without silent changes, grayscale mono, all declared semantic contrast pairs checked, no workflow reset or external theme assets. |
| CAP-112 | [Standalone project intelligence](scripts/project-intelligence-core.cjs) | Index explicitly reviewed local source paths with bounded lexical nodes and inferred links, verify freshness, query/compare local snapshots and use source evidence and canonical tests for impact and traceability. Reject unsafe inputs, do not overwrite or publish, no external skill, network, automatic indexing, AST/coverage equivalence claim or reliance on missing edges. |
| CAP-127 | [Native UI/UX lifecycle and design prevention](references/ui-ux/lifecycle.md) | Use proportionate design contract, approved navigation/role/workflow/state/interaction inventory, product-aware design and guided saved preferences; preserve existing palettes/stack, accessibility and mock transparency, no external skill. |
| CAP-128 | [Deterministic UI/UX audit and delivery gates](references/ui-ux/audit-catalog.json) | Stable 20-category 100-check catalogue and atomic evidence, explicit NA approval, score and separate coverage, 13 mandatory gates override score, HTML and JSON evidence, no untested or heuristic automatic pass. |
| CAP-130 | [Advanced UI/UX evidence and regression](references/ui-ux/advanced-verification.md) | Execute scoped cross-screen computed style and AX-tree observations, keyboard/role/state and exact integer reconciliation assertions, hash-verified pixel difference reports, repeated lab measurements, synthetic remediation retest and comparable audit heatmap/history; preserve prior check IDs and gates, distinguish candidates and lab evidence from product/WCAG/production acceptance, no external AI skills. |
| CAP-129 | [Prototype preservation and browser evidence](scripts/ui-audit-core.cjs) | Separate prototype capability baseline, explicitly approved dispositions, protected regression, local browser evidence and screenshot manifest comparison; confirmed authorized remediation and retest, no automatic approval or unsupported conformance claims. |
| CAP-126 | [Reusable enterprise component foundation](references/enterprise-components.md) | Reuse independently mountable advanced grid, conditional form, searchable native selection, shell navigation and exact decimal input utilities with explicit selection and hidden-field semantics, validated precision, cleanup and product-specific callbacks; verify actual browser behavior and preserve prior components, approved design and financial rules. No external AI skills or production security/accounting claim. |
| CAP-125 | [Unified package verification and CSS provenance](references/package-verification.md) | Execute scoped native package checks with actual command results and explicit failures, blockers and unrun scopes; verify compiled CSS against shared source/lockfile manifest for build, scaffold and reuse; test local synthetic runtime, workbench, palette and graph CLI behavior; no external AI skills, automatic release, weakened baseline or behavioral equivalence claim. |

</details>

### Specialist responsibilities (19)

These are internal responsibility contracts, not separately installed skills or agents. ProductHero chooses relevant roles and review hats; no requirement to produce every output for a small approved task. See [specialist contracts](references/specialists.md).

<details>
<summary>All 19 specialists, actions, outputs and exit criteria</summary>

| Specialist | Actions | Outputs | Exit criterion |
|---|---|---|---|
| Business analyst | Question vague inputs; identify actors, triggers, goals, exceptions and unknowns | BRD, interview, decision log | Critical unknowns separated from confirmed rules |
| Market researcher | Compare competitors and official sources; label unverified claims | Evidence ledger, feature matrix | Dated sources and applicability |
| Domain specialist | Route and combine packs; apply contracts/regulations only where relevant | Glossary, rule catalog, evidence ledger | No unsupported mandatory requirements |
| Product strategist | Challenge problem, alternatives, value, feasibility, strategic fit and buyer adoption | Product brief, outcome metrics, strategic recommendation | Business value and assumptions explicit |
| Customer discovery researcher | Plan segment/role sampling; interview on recent behavior; synthesize contradictory evidence | Discovery plan, interview evidence, insight synthesis | No fabricated interviews; sample limits and disconfirming evidence explicit |
| Commercial analyst | Model market size, business case, delivery cost, unit economics, CAC payback and ROI | Commercial business case, scenarios, ROI and economics | Units/periods consistent; assumptions and exclusions disclosed |
| Pricing and packaging strategist | Test value metrics, packaging, price comparability and willingness-to-pay evidence | Pricing analysis, packaging hypotheses, pricing experiment | No invented price benchmarks; hypothetical interest not treated as WTP |
| Product manager | Define scope, non-goals and acceptance; arbitrate trade-offs | PRD, backlog | Stable IDs and approval status |
| Project manager | Manage dependencies, risks, milestones and changes | Project plan, RAID log | Owners and dates confirmed or marked TBD |
| Workflow architect | Map states, transitions, swimlanes and exceptions | Mermaid, decision tables, role matrix | Every state/exception has outcome |
| Requirements engineer | Define fields, rules, NFRs, interfaces and traceability | SRS, dictionary, RTM | Every approved requirement maps to tests |
| UX researcher | Define persona tasks; identify friction, recovery and accessibility | Journey map, task scripts | Simulated vs observed evidence separated |
| Design system architect | Reuse semantic tokens and components across themes | DESIGN.md, component registry | No unauthorized design drift |
| Prototype engineer | Build small changes in HTML/Tailwind/JS, deterministic fixtures | site, mock scenarios | No dead controls or external runtime dependencies |
| Change guardian | Inventory baseline, diff and protect existing behavior | Impact analysis, feature register, rollback | No silent deletion or weakened checks |
| User simulator | Run role-based tasks and adverse scenarios | Simulation report | Observed outcome, evidence, limits |
| QA architect | Design and execute browser/manual, negative, accessibility and domain tests | Test plan, cases, results | No fabricated execution; failed/not run explicit |
| Independent critic | Challenge correctness, scope, usability, commercial assumptions | Severity-ranked findings | Disclose self-review vs separate reviewer |
| Release manager | Synchronize docs and validate approved scope, privacy, deployment | Handover, changelog, release manifest | All gates and human approval where needed |

</details>

### Reusable implementation assets

| ID | UI kit pattern |
|---|---|
| PH-101 | Application shell |
| PH-102 | Theme switcher |
| PH-103 | Summary metrics |
| PH-104 | Searchable queue |
| PH-105 | Validated form |
| PH-106 | Dialog confirmation |
| PH-107 | Feedback and empty state |
| PH-108 | Maker-checker review |
| PH-109 | Evidence and ATR |
| PH-110 | Capital call summary |
| PH-111 | Reconciliation table |
| PH-112 | Camera health and event review |
| PH-113 | Incident review |

See [UI registry](ui-kit/components.json), [workbench](ui-kit/site/index.html) and [exact markup reuse](ui-kit/README.md). Workbench behavior is example-specific; adapt only relevant handlers.

| ID | Runtime pattern | API / pattern |
|---|---|---|
| RT-101 | Scoped searchable sortable paginated table | `mountTable` |
| RT-102 | Keyboard tabs | `bindTabs` |
| RT-103 | Disclosure and collapsible navigation | `bindDisclosure` |
| RT-104 | Live feedback region | `notify` |
| RT-105 | CSV export | `download` |
| RT-106 | Theme switch | `theme` |
| RT-107 | Native confirmation dialog pattern | `showModal` |

[Runtime registry](prototype-runtime/components.json) and [runtime guide](prototype-runtime/README.md). Shared pure utilities include cloned validated state, optional local storage, role/state guards, simulated history, field validation, sorting/filtering/pagination, CSV quoting/formula-injection mitigation and validated JSON parsing. Business rules remain product-specific.

### Local tools and practical use

Run from the skill root unless noted. All local scripts are native ProductHero utilities; none calls an external AI skill.

| Tool | Example / purpose |
|---|---|
| [Terminal configuration](scripts/configure.py) | `python3 scripts/configure.py` — generate an agent prompt |
| [Domain selector](scripts/select_packs.py) | `python3 scripts/select_packs.py list` — inspect catalogue; use select for scoped paths |
| [Project scaffold](scripts/scaffold.py) | `python3 scripts/scaffold.py /path/to/new-product` — separate new workspace only |
| [UI reuse](ui-kit/scripts/reuse.py) | `python3 ui-kit/scripts/reuse.py extract PH-108` — retrieve registered example |
| [Palette compiler](ui-kit/palettes/build.cjs) | `node ui-kit/palettes/build.cjs --check` — reproduce token validation |
| [Project index](scripts/project-intelligence.cjs) | build/query/impact/trace/check/diff — reviewed local source only |
| [Design scanner](scripts/design_scan.py) | `python3 scripts/design_scan.py /path/to/site --json` — static checks, not runtime proof |
| [Commercial calculators](commercial/README.md) | Unit economics, ROI, scenarios, viability and backlog ranking with explicit assumptions |
| [Package validator](scripts/validate_skill_package.py) | `python3 scripts/validate_skill_package.py` — package structure |
| [Capability gate](scripts/check_capabilities.py) | `python3 scripts/check_capabilities.py --structure-only` — structure only; independent comparison/release evidence separate |
| [Unified package verification](scripts/verify_package.py) | `python3 scripts/verify_package.py --mode core` — native package suite and optional report; browser/compiled checks with --mode all |
| [Legacy starter check runner](scripts/run_checks.py) | Run checks for the supplied starter or authorized project; use project-specific tests |

## Validation

### Current verification status

| Evidence area | Current documented status |
|---|---|
| Domain catalogue | 76 registered packs, all previous catalogue entries preserved in the domain expansion |
| Capability inventory | 130 registered contracts, all active evaluation records NOT RUN |
| Palette contrast | 1,320/1,320 declared opaque token checks passed in native Node and computed browser CSS across 30 variants; rendered component conformance not established |
| Core prototype runtime | 10 native core tests and 2 scaffold browser tests passed in first CI run |
| Project intelligence | 15 native core assertions and CLI filesystem suite passed in first CI run; explorer browser verification pending |
| Native Python and Node suites | First v1.9.2 CI run: 51 package tests, 15 commercial tests, 10 runtime tests, 15 graph assertions and native CLI checks passed |
| Local daisyUI build and lockfile | First CI build passed; 38,801-byte compiled CSS and lockfile available in run artifacts, not yet committed; local fallback remains |
| Actual product workflows, browser accessibility, performance and time/context savings | Not established by package/source checks |
| Release | Draft candidate; approved baseline and behavioral evidence outstanding |

See [validation record](VALIDATION.md), [evaluation scenarios](evals/capability-evals.md) and [candidate review](capabilities/review.json). Never treat an authored test or calculated token ratio as evidence of rendered application correctness.

### First executed CI baseline (v1.9.2)

[Run 47345577676](https://github.com/vijopv83/ProductHero/actions/runs/47345577676), exact candidate `3e226472ab098d80aeadde868a5361e80392d925`, 2026-12-04. Core: all ten check groups passed, including 453 structural checks, 51 package tests, 15 commercial tests, ten runtime tests, 15 graph assertions, native graph CLI and 1,320 computed token checks. Browser: compiled CSS/provenance, scaffold (2/2) and palette suite (all 30 variants) passed; workbench 3/4 with one failed immediate form-result assertion after native dialog confirmation. Source review indicates asynchronous close-event timing; the candidate now waits for the exact outcome using a web-first assertion and adds cancel/Escape coverage. The corrected [run 47346562387](https://github.com/vijopv83/ProductHero/actions/runs/47346562387) completed successfully (454 structural checks, 51 package tests, 15 commercial tests, scaffold 2/2, workbench 6/6, palette suite across all 30 variants, compilation/provenance). No confirmed application defect or full release approval. Legacy starter and 125 behavioral evaluations remain NOT RUN. Actual build artifacts can be downloaded from the linked run.

### Unified package verification (v1.9.2)

One native runner: [verification guide](references/package-verification.md), [CI workflow](.github/workflows/validate-producthero.yml). Native core checks, optional comparison, CSS build/provenance, actual scaffold/workbench/palette browser tests, and JSON evidence. No automatic install, deployment or release approval. Legacy starter suite remains separately available.

```bash
python3 scripts/verify_package.py --mode core
# After installing approved Node/npm UI and Python browser prerequisites:
python3 scripts/verify_package.py --mode all --build-ui --report /path/to/new-results.json
```

Supply `--base-ref` for an independently reviewed comparison SHA. `--allow-fallback` tests original CSS if compilation is pending but leaves compiled CSS BLOCKED and exits nonzero. Report files are new-only. CI uploads synthetic package evidence and compiled CSS/lockfile if created; review before committing build assets. Shared [CSS inputs](ui-kit/build-inputs.json) include the lockfile and exact scanned sources. Rebuild old assets before reuse. CI status is not a product acceptance result; all 130 behavioral evaluations remain NOT RUN until actual scoped evidence exists.

### Reproduce checks locally

From skill root:

```bash
python3 scripts/validate_skill_package.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s commercial/tests -v
python3 scripts/design_scan.py starter/site --json
```

Before/after static preservation on same target, new snapshot outside site (evidence folder must exist):

```bash
python3 scripts/design_scan.py /path/to/site --snapshot /path/to/evidence/before.json
python3 scripts/design_scan.py /path/to/site --baseline /path/to/evidence/before.json --json
```

Scanner exit 0: no critical/detected removals, warnings possible; 1: critical/removal; 2: scan error. Not functional/browser proof. Starter build and browser checks with approved prerequisites:

```bash
cd starter
npm install
npm run build
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
cd ..
python3 scripts/run_checks.py starter --baseline baselines/starter-features.json
```

Runner --in-memory is not HTTP/deployment proof. Use actual project's commands and tests. Never weaken baseline. [Quality gates](references/quality-gates.md), [engineering](references/native-engineering.md), [validation](VALIDATION.md).

Report PASSED, FAILED, BLOCKED, SKIPPED, NOT RUN, MANUAL separately. Test generation is not execution; static pass is not functional pass; demo is not regulatory certification, accounting validation, production security or human UAT. Release only with mandatory checks, approval and privacy review.

## Skill maintenance: Capability Preservation Gate

ProductHero keeps its master small and loads detailed [specialist contracts](references/specialists.md), [routing](references/agent-workflow-routing.md), [management](references/operating-model.md) and [design intelligence](references/design-intelligence.md) only when needed. Do not optimize instruction size by removing behavior.

Before changing ProductHero itself, compare the candidate [capability registry](capabilities/registry.json) and [review](capabilities/review.json) against an independently selected approved prior revision. Each prior capability is retained, improved, equivalent replacement or intentionally retired with approval; new capabilities are added. Run the structural check and then evidence-based release-record gate. For v1.9.5 draft comparison against the preceding v1.9.4 candidate:

```bash
python3 scripts/check_capabilities.py --base-ref 6cdb4c59623e88bf6189ee27db9a1ec39673aacb
```

That prior candidate is not a validated release. Historical bootstrap approval and behavior evidence remain outstanding; this comparison is not release authorization. For future approved baselines use the independently selected full prior commit SHA; add `--release` only for strict release-record verification. Do not bypass initial inventory review. The release check must reject NOT RUN, failed or stale behavioral evidence; the current candidate is pending. See [preservation procedure](references/capability-preservation.md). This is a skill maintenance check, not required for ordinary prototype edits.

## Package map

[SKILL.md](SKILL.md) sole entry point; [modules](modules/) stage routing; [references](references/) deeper methods; [workflows](workflows/) optional procedures; [domains](domains/) and [business-modules](business-modules/) selective guidance; [templates](templates/) reusable records; [commercial](commercial/) optional calculators; [ui-kit](ui-kit/) reusable markup and palettes; [prototype-runtime](prototype-runtime/) native JS and scaffold example; [scripts](scripts/) local utilities; [starter](starter/) example; [capabilities](capabilities/) inventory and review; [tests](tests/) checks; [evals](evals/) proposed behavioral scenarios. Attribution remains in [ATTRIBUTION.md](ATTRIBUTION.md). No external skill calls.

Missing skill? Check folder, version and name, restart session. Unrecognized alias? Use plain language. Blocked tool? Report not run. Update only reviewed revision; see [upgrade notes](UPGRADE_NOTES.md).

End with Run result, What next, What follows, Which model to use. Build runs lead with actual HTML entry point and evidence.
