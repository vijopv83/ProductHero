# ProductHero

**Requirements → working static HTML application.**

One standalone AI skill for product owners, business analysts, designers, developers and QA. Clarify requirements, design, build, verify and deliver a runnable prototype; improve existing apps without losing approved behavior.

## What it builds

Semantic HTML5, local compiled Tailwind CSS, vanilla JavaScript by default. Working navigation, forms, tables, validations, roles, approvals and transitions according to approved requirements. Light/Black & White/Dark application themes, responsive layouts, accessible interactions, synthetic scenarios/reset, traceability and test evidence. No backend, real credentials, runtime CDN or production integration by default. No external skills.

## Reusable UI foundation

New prototypes prefer [ProductHero UI kit](ui-kit/README.md) with pinned daisyUI 5.8.3, Tailwind 4.1.18 and local HTML/JS. Reuse the [13 registered component patterns](ui-kit/components.json) and inspect the [workbench](ui-kit/site/index.html) rather than generating routine markup repeatedly. Existing products retain their approved UI stack. Compile once with `cd ui-kit && npm install && npm run build && npm run check`; store the generated CSS locally and regenerate when classes change. This candidate has original fallback CSS, but daisyUI compilation/lockfile are pending. No runtime CDN. Theme parity and real browser tests are required. No measured time saving yet.

## Install and invoke

### Codex

The v1.6.1 candidate is on [draft PR #3](https://github.com/vijopv83/ProductHero/pull/3) until approved and merged. Fresh personal installation (destination must not exist):

```bash
mkdir -p ~/.agents/skills
git clone --branch feature/taste-skill-integration \
  https://github.com/vijopv83/ProductHero.git \
  ~/.agents/skills/producthero
```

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

Runtime prerequisites: Git for clone; Python 3.10+ for included scripts; Node/npm for starter Tailwind build; Python Playwright/Chromium for starter browser tests. Ordinary tooling, not external skills. Keep approved existing stack.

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
| Design | /design, /shape, /website, /design-directions, /variants, /redesign, /adapt, /polish, /harden, /unhappy |
| Build/fix | /prototype, /build, /craft, /improve, /experiment, /debug, /tdd |
| Review/test | /critique, /ui-audit, /simulate, /test, /audit, /code-review, /verify, /finalize |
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

### 1. Domain intelligence packs

Load the relevant pack only when the requirements call for it. Each pack supplies discovery questions, rule-modeling guidance, personas, scenario families, research starting points, screen archetypes and design considerations. These are guidance, not pre-approved business policies or complete ready-made applications.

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

### 3. Twelve native design directions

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

Selection uses heuristic task fit (25%), clarity (20%), accessibility (20%), consistency (15%), responsive fit (10%) and performance (10%). These are design decision aids, not measured usability scores. Avoid random theme changes or unnecessary design alternatives for approved applications.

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
Domain: [BFSI / PE / hedge fund / Vision AI / general or mixed].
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

## Validation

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

Before changing ProductHero itself, compare the candidate [capability registry](capabilities/registry.json) and [review](capabilities/review.json) against an independently selected approved prior revision. Each prior capability is retained, improved, equivalent replacement or intentionally retired with approval; new capabilities are added. Run the structural check and then evidence-based release-record gate. For this initial v1.6.1 bootstrap:

```bash
python3 scripts/check_capabilities.py --bootstrap
python3 scripts/check_capabilities.py --bootstrap --release
```

For future versions use `--base-ref <approved-prior-commit>` instead of `--bootstrap` (full Git commit SHA). The release check must reject NOT RUN, failed or stale behavioral evidence; the current candidate is pending. See [preservation procedure](references/capability-preservation.md). This is a skill maintenance check, not required for ordinary prototype edits.

## Package map

[SKILL.md](SKILL.md) sole entry point; [modules](modules/) stage routing; [references](references/) deeper methods; [workflows](workflows/) optional procedures; [templates](templates/) reusable records; [commercial](commercial/) optional calculators; [starter](starter/) example; [tests](tests/) checks; [evals](evals/) proposed behavioral scenarios. Attribution remains in [ATTRIBUTION.md](ATTRIBUTION.md). No external skill calls.

Missing skill? Check folder, version and name, restart session. Unrecognized alias? Use plain language. Blocked tool? Report not run. Update only reviewed revision; see [upgrade notes](UPGRADE_NOTES.md).

End with Run result, What next, What follows, Which model to use. Build runs lead with actual HTML entry point and evidence.
