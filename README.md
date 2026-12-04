# ProductHero

**Requirements → working static HTML application.**

One standalone AI skill for product owners, business analysts, designers, developers and QA. Clarify requirements, design, build, verify and deliver a runnable prototype; improve existing apps without losing approved behavior.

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

The v1.9.1 candidate is on [draft PR #3](https://github.com/vijopv83/ProductHero/pull/3) until approved and merged. Fresh personal installation (destination must not exist):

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

### How to select and combine packs

ProductHero has **28 industry packs, 12 BFSI specialist overlays, 20 Fund Administration overlays and 16 reusable business modules** — 76 selectively loaded local references, not separate skills or completed applications. Use the [full catalogue](domains/README.md) and [composition procedure](references/domain-composition.md). The six lifecycle modules remain unchanged.

Choose a primary domain, optional additional domains, applicable BFSI overlays and only the horizontal business modules needed by the approved requirements. Ordinary language is sufficient; IDs make selection repeatable. Overlapping guidance is reconciled in one canonical requirements/rules register; no pack automatically authorizes scope expansion.

#### All industry domains

| ID | Pack | Starting design mode / direction |
|---|---|---|
| DOM-01 | [BFSI](domains/bfsi.md) | Operate / Controlled workflow |
| DOM-02 | [Private Equity & VC](domains/private-equity.md) | Operate / Ledger clarity |
| DOM-03 | [Hedge Funds](domains/hedge-funds.md) | Operate / Portfolio lens |
| DOM-04 | [Vision AI](domains/vision-ai.md) | Operate / Signal room |
| DOM-05 | [General](domains/general.md) | Operate / Guided setup |
| DOM-06 | [Insurance](domains/insurance.md) | Operate / Controlled workflow |
| DOM-07 | [Retail & E-commerce](domains/retail-ecommerce.md) | Operate / Local commerce |
| DOM-08 | [Education & EdTech](domains/education-edtech.md) | Read / Editorial field guide |
| DOM-09 | [Manufacturing](domains/manufacturing.md) | Operate / Controlled workflow |
| DOM-10 | [Logistics & Supply Chain](domains/logistics-supply-chain.md) | Operate / Signal room |
| DOM-11 | [Healthcare](domains/healthcare.md) | Operate / Controlled workflow |
| DOM-12 | [Real Estate & Construction](domains/real-estate-construction.md) | Operate / Portfolio lens |
| DOM-13 | [Agriculture & AgriTech](domains/agriculture-agritech.md) | Operate / Branch desk |
| DOM-14 | [Government & Public Services](domains/government-public-services.md) | Operate / Guided setup |
| DOM-15 | [Hospitality & Travel](domains/hospitality-travel.md) | Operate / Guided setup |
| DOM-16 | [Fund Administration](domains/fund-administration.md) | Operate / Ledger clarity |
| DOM-17 | [Cybersecurity](domains/cybersecurity.md) | Operate / Signal room |
| DOM-18 | [Telecommunications](domains/telecommunications.md) | Operate / Signal room |
| DOM-19 | [Energy & Utilities](domains/energy-utilities.md) | Operate / Signal room |
| DOM-20 | [LegalTech](domains/legaltech.md) | Operate / Evidence notebook |
| DOM-21 | [Pharma & Life Sciences](domains/pharma-life-sciences.md) | Operate / Controlled workflow |
| DOM-22 | [Automotive](domains/automotive.md) | Operate / Branch desk |
| DOM-23 | [Media & Entertainment](domains/media-entertainment.md) | Operate / Editorial spotlight |
| DOM-24 | [IT Operations](domains/it-operations.md) | Operate / Signal room |
| DOM-25 | [Environmental & ESG](domains/environmental-esg.md) | Operate / Portfolio lens |
| DOM-26 | [Nonprofit & NGO](domains/nonprofit-ngo.md) | Operate / Controlled workflow |
| DOM-27 | [Professional Services](domains/professional-services.md) | Operate / Ledger clarity |
| DOM-28 | [Food & Beverage](domains/food-beverage.md) | Operate / Local commerce |

#### Fund Administration specialist overlays

Use DOM-16 for cross-fund administration, adding DOM-02 (PE) and/or DOM-03 (HF) only when applicable. The selector accepts repeated `--fund` flags; selecting an FA overlay automatically includes DOM-16. The terminal questionnaire offers these overlays for fund-related domain choices.

| ID | Overlay |
|---|---|
| FA-01 | [Fund setup](domains/fund-administration/fund-setup.md) |
| FA-02 | [Investor relations](domains/fund-administration/investor-relations.md) |
| FA-03 | [Investor onboarding](domains/fund-administration/investor-onboarding.md) |
| FA-04 | [Transfer agency](domains/fund-administration/transfer-agency.md) |
| FA-05 | [Commitments & closings](domains/fund-administration/commitments-closings.md) |
| FA-06 | [Capital calls](domains/fund-administration/capital-calls.md) |
| FA-07 | [Equalization & rebalancing](domains/fund-administration/equalization-rebalancing.md) |
| FA-08 | [Distributions](domains/fund-administration/distributions.md) |
| FA-09 | [Subscriptions & redemptions](domains/fund-administration/subscriptions-redemptions.md) |
| FA-10 | [Fund accounting](domains/fund-administration/fund-accounting.md) |
| FA-11 | [NAV & valuation](domains/fund-administration/nav-valuation.md) |
| FA-12 | [Fees & expenses](domains/fund-administration/fees-expenses.md) |
| FA-13 | [Treasury & cash](domains/fund-administration/treasury-cash.md) |
| FA-14 | [Portfolio administration](domains/fund-administration/portfolio-administration.md) |
| FA-15 | [Reconciliation](domains/fund-administration/reconciliation.md) |
| FA-16 | [Regulatory compliance](domains/fund-administration/regulatory-compliance.md) |
| FA-17 | [Reporting](domains/fund-administration/reporting.md) |
| FA-18 | [Document management](domains/fund-administration/document-management.md) |
| FA-19 | [Integration](domains/fund-administration/integration.md) |
| FA-20 | [Fund operations oversight](domains/fund-administration/operations-oversight.md) |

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

#### BFSI specialist overlays

The parent DOM-01 is included automatically when selecting any BFSI overlay.

| ID | Overlay | ID | Overlay |
|---|---|---|---|
| BFSI-01 | [Retail banking](domains/bfsi/retail-banking.md) | BFSI-07 | [Wealth management](domains/bfsi/wealth-management.md) |
| BFSI-02 | [NBFC lending](domains/bfsi/nbfc-lending.md) | BFSI-08 | [Trade finance](domains/bfsi/trade-finance.md) |
| BFSI-03 | [Gold loans](domains/bfsi/gold-loans.md) | BFSI-09 | [Regulatory technology](domains/bfsi/regulatory-technology.md) |
| BFSI-04 | [Microfinance](domains/bfsi/microfinance.md) | BFSI-10 | [Risk management](domains/bfsi/risk-management.md) |
| BFSI-05 | [Co-operative institutions](domains/bfsi/cooperative-institutions.md) | BFSI-11 | [Financial audit](domains/bfsi/financial-audit.md) |
| BFSI-06 | [Digital payments](domains/bfsi/digital-payments.md) | BFSI-12 | [Treasury](domains/bfsi/treasury.md) |

#### Cross-domain business modules

Reusable discovery, workflow, rules, screen, exception and test guidance; not executable CRM/ERP engines.

| ID | Module | ID | Module |
|---|---|---|---|
| BIZ-01 | [CRM & Sales](business-modules/crm-sales.md) | BIZ-09 | [Document Management](business-modules/document-management.md) |
| BIZ-02 | [HRMS](business-modules/hrms.md) | BIZ-10 | [Identity & Access](business-modules/identity-access.md) |
| BIZ-03 | [ERP & Accounting](business-modules/erp-accounting.md) | BIZ-11 | [Analytics & BI](business-modules/analytics-bi.md) |
| BIZ-04 | [Procurement](business-modules/procurement.md) | BIZ-12 | [Asset Management](business-modules/asset-management.md) |
| BIZ-05 | [Inventory](business-modules/inventory.md) | BIZ-13 | [Learning Management](business-modules/learning-management.md) |
| BIZ-06 | [Project Management](business-modules/project-management.md) | BIZ-14 | [Customer Engagement](business-modules/customer-engagement.md) |
| BIZ-07 | [Audit & Compliance](business-modules/audit-compliance.md) | BIZ-15 | [Booking & Scheduling](business-modules/booking-scheduling.md) |
| BIZ-08 | [Service Management](business-modules/service-management.md) | BIZ-16 | [Workflow Automation](business-modules/workflow-automation.md) |

### Interactive prompt builder (terminal)

The graphical builder shown in a ChatGPT response is not part of the terminal or README. ProductHero supports two local ways to configure a project.

**Recommended: ask ProductHero directly inside Codex.** Open the product workspace and type:

```text
$producthero

Start a new project. Ask me the missing configuration and requirement
questions one at a time in this terminal. Show numbered options where
useful; accept plain language. Reuse answers from existing files.
```

ProductHero asks for product/task, primary and optional additional domains, applicable BFSI overlays, business modules, design mode and material requirements. It should not repeat information already provided or force an interview for an approved small change.

**Optional: standalone terminal questionnaire.** From any folder, run (adjust the path for your installation):

```bash
python3 ~/.agents/skills/producthero/scripts/configure.py
```

Choose numbered options or exact IDs/names, comma-separated for multiple selections. Press Enter to skip optional selections or use a displayed default. The questionnaire reads the installed catalogue, automatically includes the BFSI parent when needed and prints a copy-ready prompt. Copy the prompt into Codex in your **product workspace**. It does not invoke Codex, write files, approve scope or build the application itself. Ctrl+C cancels. No GUI, new dependency or external skill is required.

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
Business modules: [required modules only]
Design: choose mode/direction per task; preserve approved tokens.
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
| PE/HF fund administration | DOM-02 + DOM-03 | None by default | BIZ-03, BIZ-09, BIZ-16 |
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

The output is JSON listing selected IDs, local reference paths, design suggestions and deduplicated existing UI component IDs. It includes the BFSI parent when needed and rejects unknown or wrong-kind IDs. It does not write a project, load all pack contents, approve scope or build an application. Record selected IDs/rationale with the product's requirements; pass approved requirements to the build workflow. Skip this step for routine small edits.


### 1. Domain intelligence packs

The following five original packs illustrate the guidance structure in detail. Load relevant original or new packs only when requirements call for them. Each pack supplies discovery questions, rule-modeling guidance, personas, scenario families, research starting points, screen archetypes and design considerations. These are guidance, not pre-approved business policies or complete ready-made applications.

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

Before changing ProductHero itself, compare the candidate [capability registry](capabilities/registry.json) and [review](capabilities/review.json) against an independently selected approved prior revision. Each prior capability is retained, improved, equivalent replacement or intentionally retired with approval; new capabilities are added. Run the structural check and then evidence-based release-record gate. For v1.9.1 draft comparison against the preceding v1.9.0 candidate:

```bash
python3 scripts/check_capabilities.py --base-ref b59e16ba2ce9bd3c280a11ec21e49bf49fac14d7
```

That prior candidate is not a validated release. Historical bootstrap approval and behavior evidence remain outstanding; this comparison is not release authorization. For future approved baselines use the independently selected full prior commit SHA; add `--release` only for strict release-record verification. Do not bypass initial inventory review. The release check must reject NOT RUN, failed or stale behavioral evidence; the current candidate is pending. See [preservation procedure](references/capability-preservation.md). This is a skill maintenance check, not required for ordinary prototype edits.

## Package map

[SKILL.md](SKILL.md) sole entry point; [modules](modules/) stage routing; [references](references/) deeper methods; [workflows](workflows/) optional procedures; [templates](templates/) reusable records; [commercial](commercial/) optional calculators; [starter](starter/) example; [tests](tests/) checks; [evals](evals/) proposed behavioral scenarios. Attribution remains in [ATTRIBUTION.md](ATTRIBUTION.md). No external skill calls.

Missing skill? Check folder, version and name, restart session. Unrecognized alias? Use plain language. Blocked tool? Report not run. Update only reviewed revision; see [upgrade notes](UPGRADE_NOTES.md).

End with Run result, What next, What follows, Which model to use. Build runs lead with actual HTML entry point and evidence.
