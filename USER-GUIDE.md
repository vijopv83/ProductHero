# ProductHero — detailed user guide

For the worked, story-driven introduction see the [README](README.md). This guide preserves the complete feature and usage reference.

> **Turn ideas into products people can actually use.**
>
> From a rough idea, a screenshot or an existing HTML application to a working interactive prototype — with business rules, design, testing and documentation connected.

**One AI skill. One product journey. No external AI skills required.**

ProductHero is an AI-assisted product development skill for Codex and other compatible coding agents. It brings the thinking of a product owner, business analyst, researcher, designer, developer and tester into one workflow.

It does not simply generate a screen. It helps you decide what to build, understand how it should work, build it, verify it and explain it to the people who will take it forward.

[Get started](#get-started) · [Example prompts](#example-prompts) · [What you get](#what-you-get) · [Capabilities](#from-idea-to-delivery)

---

## Start anywhere

Imagine you have a client meeting approaching. You need more than a presentation: you need something the client can click, explore and challenge.

ProductHero meets you wherever you are.

| What you have | What ProductHero helps you create |
|---|---|
| A rough idea | Clarified requirements and a working first prototype |
| A requirements document or notes | Business workflows, screens, rules and acceptance criteria |
| A screenshot, sketch or design reference | Responsive, interactive HTML based on the visible design |
| A sample HTML file | A customized application using its relevant layout and patterns |
| An existing HTML application | Scoped improvements with regression protection |
| A broken or inconsistent interface | Evidence-backed findings, approved fixes and retests |
| A working prototype ready for handoff | Specifications, test cases, traceability and a walkthrough |

## Follow one product from idea to real application

[Reference journey](examples/review-journey/README.md) is a small synthetic independent-review example: discovery → explicit product JSON → daisyUI mock → design, requirements, QA and schedule → implementation prompt → local real HTTP/SQLite application. The actual application supports a limited scope; it is not production-ready. See the [example gallery](examples/README.md) and [capability cookbook](examples/capability-cookbook.md) for copyable prompts, outputs and limitations.

## Get started

### 1. Install in Codex

Clone ProductHero into your personal skills folder (use a new destination):

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/vijopv83/ProductHero.git ~/.agents/skills/producthero
```

The default branch is `main`. The available package is suitable for supervised prototyping; independent release acceptance is still outstanding. For project-only installation, place the skill under the product's `.agents/skills/producthero/` directory.

Already installed? Check your branch and local changes before updating. If you are already on `main` and have no conflicting edits:

```bash
cd ~/.agents/skills/producthero
git status
git branch --show-current
git pull --ff-only origin main
```

If your old installation is on another branch, review local changes before switching to `main`; do not reset or overwrite them. Restart the Codex session if the skill is not discovered. Keep the entire skill folder, not just its [SKILL.md](SKILL.md).

### 2. Open your product workspace

Open the project you want to build or improve in Codex. Keep your requirements, screenshots, approved decisions and existing source there. Start with an empty product workspace if you have no source yet.

### 3. Invoke ProductHero

Send the following **in the Codex conversation**, not in the shell:

```text
$producthero

Help me build a product prototype. Start with what I have,
ask only the questions that materially affect the product,
and deliver working HTML with verification evidence.
```

Use plain language if the host does not recognize the skill invocation. ProductHero's slash aliases are conversational shortcuts, not registered terminal or application commands.

### Using ChatGPT Projects or another AI agent

Make the complete ProductHero folder available as authorized repository context or project files, including [SKILL.md](SKILL.md), the [modules](modules/) and relevant references. Tell the agent to follow SKILL.md, load only what the task needs and report any tools or files it cannot access.

This is context-based usage unless the host supports native skill installation. Creating files, running code and browser verification require appropriate agent tools and permissions.

## Example prompts

### Start fresh — you have an idea, not a design

You want to build a new audit management system, but you do not yet know all the screens or business rules.

```text
$producthero

I want to build an internal audit application for financial institutions.

Guide me through the important product decisions one question at a time.
Identify users, roles, audit workflows, approvals, exceptions and
management reports. Propose a design and confirm material business rules.

Once scope is approved, build an interactive static HTML prototype
with synthetic data, role switching, three themes and realistic workflows.
Create the relevant specifications, test cases and test evidence.
```

**You get:** a structured product definition, design direction, working prototype and supporting documentation. ProductHero can also help research competitors, estimate viability and prioritize an MVP before building.

### Start with a screenshot or image

You have a sketch, a screenshot of a dashboard or a visual reference you like. Attach the image in your agent conversation or provide its path.

```text
$producthero

Use the attached dashboard screenshot as a visual reference.

Identify its layout, hierarchy, components and visible interactions.
Separate what is observable from what must be confirmed.
Preserve the visual intent, improve responsive behavior and accessibility,
and turn the approved design into working HTML with synthetic data.

Do not invent hidden business rules or copy proprietary assets.
Show me the runnable result and the checks you performed.
```

**You get:** an interpreted screen design, reusable components and a clickable HTML implementation — not just another image. A screenshot alone cannot establish hidden workflows, calculations or permissions; those require confirmation.

### Start with sample HTML

You have a sample HTML page or template that has the look and feel you want.

```text
$producthero

Inspect ./sample.html and its local assets as a design reference.

Reuse the applicable layout, components and interaction patterns.
Build a loan origination prototype around the approved business workflow.
Keep the visual language consistent across all screens.
Use synthetic customer data, validations and realistic exception paths.
Identify missing requirements rather than guessing.
Deliver runnable HTML and test evidence.
```

**You get:** a customized application, not a generic starter or a blind copy of the sample. ProductHero preserves approved stack and design decisions where applicable.

### Improve an existing application

Your prototype already works. You want to introduce a new feature without breaking everything you built previously.

```text
$producthero

Inspect the existing application before modifying anything.
Add an independent reviewer approval step to the current workflow.

Identify affected HTML, JavaScript, CSS, business rules and tests.
Preserve existing screens, features, roles, data and themes.
Confirm only material changes to permissions or workflow rules.
Implement the approved change, run affected and protected regression tests,
and update the requirements and traceability records.
```

**You get:** a focused change, impact analysis, updated behavior, regression evidence and a record of what changed. ProductHero must not replace the application with its starter.

### Audit an application before delivery

```text
$producthero

Audit this application without changing its source.
Review the UI/UX, functional behavior, role permissions,
accessibility, responsive layouts, business rules and error states.

Use the applicable ProductHero checks. Produce a prioritized HTML
quality report with evidence, findings, coverage gaps and readiness verdict.
Do not mark unexecuted checks as passed.
```

**You get:** a structured quality assessment, evidence and a prioritized remediation plan. Request approved fixes and retests in a separate step.

## From idea to delivery

Think of ProductHero as six connected chapters in your product's story.

### 1. Discover — understand the problem before building

ProductHero helps you turn vague ideas into clear decisions. It asks focused questions, maps stakeholders and workflows, identifies business rules and exceptions, defines permissions and acceptance criteria, and builds a traceable plan with priorities, dependencies, risks and milestones. It uses 19 specialist responsibility contracts as guidance, not separate delegated agents.

Need stakeholder input? It can create questionnaires and decision maps. Need to explore an uncertain path? It can propose a disposable experiment instead of changing the real product.

[Requirements module](modules/01-requirements.md) · [Discovery workflow](workflows/01-grill-me.md)

### 2. Validate — decide whether the product is worth building

When needed, ProductHero helps investigate market alternatives, customer problems, competitor positioning, differentiation, build-versus-buy choices and commercial viability.

It can prepare customer discovery plans, TAM/SAM/SOM estimates, pricing and packaging hypotheses, unit economics, break-even analysis, customer ROI, sensitivity scenarios and a prioritized MVP. Source evidence and assumptions remain separate; a high score cannot override a mandatory control.

[Evidence module](modules/02-evidence.md) · [Commercial toolkit](commercial/README.md)

### 3. Design — make the product feel right

A banking operations dashboard should not look or behave like a marketing website. ProductHero chooses layouts according to the task, audience, risk, information density and brand.

It supports four design modes, 18 design directions, ten original palettes and approved custom branding. It can create screen maps, design alternatives, responsive layouts, component contracts, typography and semantic tokens; refine error, empty and loading states; and plan original art direction, purposeful motion or an interactive presentation.

Applications support Light, Dark and Black & White appearances, with functionality and state intended to remain consistent across themes.

[Design module](modules/03-design.md) · [Palette system](references/palette-system.md) · [Expressive design](references/expressive-design.md)

### 4. Build — make it click, not just look good

ProductHero turns approved requirements into runnable HTML, local Tailwind CSS, daisyUI and vanilla JavaScript by default. It can use an existing approved stack instead.

Forms, validations, navigation, data grids, filters, pagination, dialogs, permissions, approvals, exact decimal inputs, synthetic records, resettable workflows and exports can become interactive rather than decorative.

The package includes 13 UI kit examples, seven reusable runtime patterns and five enterprise component patterns. A safe scaffold helps start new projects without overwriting existing applications.

For larger existing projects, a local source index helps identify relationships, change impact and traceability candidates. It is a bounded lexical index, not a complete dependency graph; the agent must verify the actual source.

[Build module](modules/04-build-html.md) · [UI kit](ui-kit/README.md) · [Enterprise patterns](references/enterprise-components.md) · [Prototype runtime](prototype-runtime/README.md) · [Project intelligence](references/project-intelligence.md)

### 5. Verify — find problems before your client does

ProductHero includes a quality engineering workflow with a 100-check UI/UX catalogue and 13 mandatory delivery gates. It supports role and persona scenarios, business-rule assertions, negative and boundary testing, root-cause debugging, test-driven changes and protected regression.

Its local tools can record browser screenshots, console errors, responsive behavior, selected accessibility-tree observations, typography and component consistency, exact pixel differences, remediation retests, timing and bounded heap measurements. It can generate HTML audit reports, scorecards, screen heatmaps and comparable historical results.

Scores never override blockers. An authored test is not an executed test, and a browser check is not full accessibility certification or production security verification.

[Verification module](modules/05-verify.md) · [UI/UX execution](references/ui-ux/execution.md) · [Advanced verification](references/ui-ux/advanced-verification.md)

### 6. Deliver — turn the demo into a handoff

A working prototype is more useful when developers know what to implement and testers know what to verify.

ProductHero can produce relevant BRD, PRD and SRS documents, workflows, field definitions, permission matrices, integration assumptions, backlog, acceptance criteria, test cases, traceability, UAT scenarios, a client walkthrough, handoff records and release readiness. It also supports teaching, plain-language explanations and agent-readable documentation for continuing work in another session.

Publication requires explicit approval and privacy review. Only approved synthetic prototypes should be shared publicly.

[Delivery module](modules/06-deliver.md) · [Output contract](references/output-contract.md)

## Domain intelligence — build for your business

ProductHero contains 76 selectable guidance packs: 28 primary domains, 12 BFSI overlays, 20 Fund Administration overlays and 16 cross-domain business modules. The agent loads relevant guidance instead of everything at once.

**Primary industries (28):** BFSI · Private Equity & VC · Hedge Funds · Vision AI · General · Insurance · Retail & E-commerce · Education & EdTech · Manufacturing · Logistics & Supply Chain · Healthcare · Real Estate & Construction · Agriculture & AgriTech · Government & Public Services · Hospitality & Travel · Fund Administration · Cybersecurity · Telecommunications · Energy & Utilities · LegalTech · Pharma & Life Sciences · Automotive · Media & Entertainment · IT Operations · Environmental & ESG · Nonprofit & NGO · Professional Services · Food & Beverage.

**Reusable business modules (16):** CRM & Sales · HRMS · ERP & Accounting · Procurement · Inventory · Project Management · Audit & Compliance · Service Management · Document Management · Identity & Access · Analytics & BI · Asset Management · Learning Management · Customer Engagement · Booking & Scheduling · Workflow Automation.

**BFSI specialization (12):** Retail banking · NBFC lending · Gold loans · Microfinance · Co-operative institutions · Digital payments · Wealth management · Trade finance · Regulatory technology · Risk management · Financial audit · Treasury.

**Fund Administration specialization (20):** Fund setup · Investor relations · Investor onboarding · Transfer agency · Commitments & closings · Capital calls · Equalization & rebalancing · Distributions · Subscriptions & redemptions · Fund accounting · NAV & valuation · Fees & expenses · Treasury & cash · Portfolio administration · Reconciliation · Regulatory compliance · Reporting · Document management · Integration · Fund operations oversight.

For example, combine BFSI + Gold Loans + Audit & Compliance to plan a branch audit tool, or Fund Administration + Capital Calls + Reconciliation to design a fund operations workflow.

These packs provide specialist guidance and acceptance questions, not completed applications, verified regulations or universal financial rules. Confirm actual policy and governing documents.

[Domain catalogue](domains/catalog.json) · [Domain composition](references/domain-composition.md) · [Business modules](business-modules/README.md)

## What you get

For a build request, the main deliverable is an actual runnable HTML entry point. Supporting artifacts are created according to the approved scope, not as unnecessary prerequisites.

| Deliverable | Why it matters |
|---|---|
| Interactive HTML prototype | Click through realistic product journeys |
| Local CSS, JavaScript and reusable components | Maintain and extend the implementation |
| Synthetic data and role-based scenarios | Demonstrate normal and exception workflows |
| Design system and component specifications | Keep screens consistent across the application |
| BRD / PRD / SRS, business rules and workflow diagrams | Align stakeholders and developers |
| Backlog, milestones, decisions and risks | Plan and track delivery |
| Test cases, Playwright tests and RTM | Link requirements to verification |
| HTML audit report, screenshots and actual test results | Understand defects and coverage gaps |
| Walkthrough, handoff and release checklist | Demo, train and continue development |
| Commercial analysis (when requested) | Support product and investment decisions |

An illustrative project structure:

```text
my-product/
├── site/
│   ├── index.html          # Runnable application
│   └── assets/             # Local CSS and JavaScript
├── design-system/          # Design decisions and tokens
├── spec/                   # Requirements, rules and traceability
├── tests/                  # Applicable executable tests
└── evidence/               # Actual results and quality reports
```

Open the HTML entry point or use a local server if the application needs HTTP:

```bash
python3 -m http.server 8000 --directory site
```

Open http://localhost:8000 in your browser. Exact paths and outputs depend on your project. Markdown, CSV, Mermaid and HTML are standard outputs; DOCX, PDF, XLSX and PPTX can be generated when requested and supported by the host's tools.

## Design artifacts — hand over more than a screenshot

Design delivery includes editable design tokens, generated CSS, screen and component contracts, state and requirement mappings, a theme preview and a static contrast/gap report. The existing design master, brand guidelines, native palette system, wireframes, responsive behavior and rendered acceptance remain relevant. The preview is not an application or accessibility certification. Font profiles use system defaults or licensed local assets after review.

```text
$producthero

Generate design artifacts for the approved product scope.
Include screen map, component contracts, all relevant interaction states,
theme tokens and CSS, typography, responsive rules, keyboard behavior,
traceability and design review. Preserve approved design and report gaps.
```

[Design artifact guide](references/design-artifacts.md) · [Font profiles](examples/font-profiles.md) · [Existing design starter](starter/design-system/)

## Deliver one HTML file — or keep modular source

Ask ProductHero for a portable standalone demo. The native delivery engine compiles daisyUI for the actual product, embeds approved local CSS, classic JavaScript and licensed media, preserves the source, and produces a build report. A separate Chromium parity gate checks selected tasks on the modular HTTP version and the offline file version. A reviewed synthetic demo can also be packaged for GitHub Pages; no automatic deployment.

```text
$producthero

Build a working daisyUI prototype with modular development source.
Deliver a self-contained HTML file for offline walkthroughs.
Verify the same approved workflows in both delivery forms and provide
the build and browser verification reports. Prepare a Pages ZIP only
if I authorize public synthetic content.
```

[Standalone delivery guide](references/standalone-delivery.md) explains the supported subset, licensing, commands and verification limits.

## From prototype to the actual application

A demo is only the beginning. Ask ProductHero for an artifact delivery mode: experiment, client-demo, MVP, developer, QA, project management or complete. The native artifact engine generates a canonical product snapshot, selected requirements and workflow documents, requirement–screen–feature–test mapping, private searchable documentation portal, version changes and release notes. It detects missing references and drift; it does not claim executed coverage or semantic approval from a mapping.

Developer, QA, project-management and complete modes include a **build-the-actual-application prompt** for your coding agent. It guides real frontend/backend work, persistence, server-side authorization, API contracts, migrations, integrations and tests against approved requirements. ProductHero's default build remains static HTML; a mock is not production security.

```text
$producthero

Use complete product package delivery mode.
Create and validate the canonical product definition, generate the
applicable specifications, workflow and test artifacts, and a private
delivery package. Include the actual application implementation prompt
for Codex, with open decisions and the approved prototype as references.
Keep all evidence truthful. Do not deploy or publish.
```

[Artifact management guide](references/artifact-management.md) · [Actual application prompt](templates/artifacts/build-actual-application.md). Optional native DOCX, XLSX, PDF and PPTX exports require approved local libraries and visual review.

### Choose your delivery mode

| Mode | Purpose |
|---|---|
| experiment | Disposable exploration and basic evidence |
| client-demo | Demonstration, workflow and design artifacts |
| mvp | Prioritized requirements, scope and design |
| developer | Specifications, design and actual-application handoff |
| qa | Test cases, traceability and engineering handoff |
| project-management | WBS, capacity, schedule, costs and execution plan |
| complete | All applicable artifacts; missing inputs are blocked |

Optional terminal setup: `python3 scripts/configure.py --extended`. Generate a searchable offline cookbook with `python scripts/capability_cookbook.py --out /tmp/producthero-cookbook.html`. Select the artifact mode in delivery preferences, or ask in conversation.

## Plan the actual delivery

Choose **Project Management** mode to turn reviewed features into a task-linked delivery plan. Provide explicit task estimates, resource pools and working calendars. ProductHero calculates dependency-only critical path, a capacity-constrained forecast, sprint allocations, milestone dates and costs, and produces WBS, Gantt, RAID/RACI, traceability, change impact and an execution prompt. Complete mode includes the same plan when inputs are supplied. The plan remains a forecast until reviewed; missing inputs are blocked.

[Project planning guide](references/project-planning.md).

```text
$producthero

Use Project Management mode. Derive task candidates from approved features,
collect reviewed estimates, dependencies, capacity, rates and working calendar.
Calculate CPM separately from the resource-constrained forecast. Generate WBS,
Gantt, budget, milestones, RAID/RACI and traceability. Do not invent dates.
```

### Build the actual application

```text
$producthero

Use the approved product definition, design, prototype and implementation
prompt to plan and build real vertical slices in the authorized product repo.
Confirm material architecture and security decisions. Implement real data,
APIs, server authorization, transactional rules and tests. Record evidence,
open scope and rollback plan. Do not deploy without separate approval.
```

[Engineering workflow](references/actual-application-engineering.md) · [Local reference application](examples/review-journey/README.md)

### Complete package layout

```text
product/
  product.json
  site/                 # maintainable prototype
  design-system/        # approved design sources
  dist/                 # standalone HTML and build evidence
  artifacts/            # generated specs, design, RTM, plan, portal, prompts
  office/               # optional native documents
  tests/                # executable tests
  evidence/             # actual results
  delivery.zip          # verified, explicitly approved private attachments
```

Paths are illustrative. Native artifact output is a flat manifest-verified directory; do not move generated files before verification.

## Quick commands

Use any of these conversational aliases after invoking ProductHero, or describe the task in plain English.

| Goal | Examples |
|---|---|
| Explore and plan | `/start`, `/discover`, `/grill-me`, `/wayfinder`, `/to-questionnaire`, `/plan`, `/import`, `/status` |
| Research and business case | `/research`, `/competitors`, `/customer-discovery`, `/viability`, `/market-size`, `/pricing`, `/unit-economics`, `/roi`, `/prioritize` |
| Design and polish | `/design`, `/shape`, `/website`, `/design-directions`, `/variants`, `/redesign`, `/adapt`, `/polish`, `/unhappy`, `/harden`, `/art-direction`, `/motion-plan`, `/showcase` |
| Build and improve | `/prototype`, `/craft`, `/build`, `/improve`, `/experiment`, `/debug`, `/tdd` |
| Understand existing code | `/map-project`, `/explain`, `/impact`, `/trace`, `/find-dependencies`, `/graph-diff`, `/coverage`, `/architecture` |
| Verify | `/critique`, `/ui-audit`, `/simulate`, `/test`, `/audit`, `/code-review`, `/verify`, `/finalize` |
| Deliver and learn | `/walkthrough`, `/handoff`, `/release`, `/teach`, `/wait-what`, `/writing-for-agents` |

Prefer a guided setup? From the skill folder, optionally run `python3 scripts/configure.py` and paste the generated prompt into your agent.

## One standalone skill

No external AI skills, hosted index, external agent delegation or required model API. ProductHero uses its own modules, reusable code, templates and local utilities. It loads only relevant references and protects both application features and the skill's own capability contracts during changes.

Git, Python, Node/npm and Playwright/Chromium are ordinary optional or task-dependent development tools. For actual local CSS compilation and browser verification, install the applicable prerequisites. See the [UI kit guide](ui-kit/README.md), [runtime guide](prototype-runtime/README.md) and [package verification guide](references/package-verification.md).

## What is verified?

ProductHero has 136 registered capability contracts. The integrated reference candidate's [native core, browser, standalone, benchmark and artifact CI](https://github.com/vijopv83/ProductHero/actions/runs/47446179235) passed, including local CSS compilation, synthetic workflow assertions, design artifacts and the real local application approval test. See the [README evidence table](README.md#evidence-not-promises) for the exact scope. These are package checks, not complete agent behavior or product acceptance.

The broader [acceptance checks](references/release-acceptance-v1.9.5.md) and all 136 [behavioral evaluations](evals/capability-evals.md) require further evidence. The initial [axe-core run](https://github.com/vijopv83/ProductHero/actions/runs/47435443170) detected actual table contrast defects; the contrast correction passed the [subsequent integration benchmark](https://github.com/vijopv83/ProductHero/actions/runs/47437996728). See [paired evaluation preparation](evals/README.md) for the local evaluation process. Full screen-reader accessibility, general defect-detection accuracy, long-duration performance and independent release acceptance are not established.

Use ProductHero for supervised prototyping and improvement. Mock permissions are not production security, simulated calculations are not validated accounting, and static HTML is not a production backend. No real customer data, credentials or confidential assets should be published. [Validation records](VALIDATION.md) · [Capability registry](capabilities/registry.json) · [Evidence register](capabilities/review.json)

## Explore the skill

[Skill instructions](SKILL.md) · [Six modules](modules/) · [Workflows](workflows/) · [Templates](templates/) · [References](references/) · [Example starter](starter/) · [Local utilities](scripts/) · [Capability preservation](references/capability-preservation.md) · [License](LICENSE) · [Attribution](ATTRIBUTION.md)

---

**Start with an idea. Finish with something you can demonstrate, test and hand over.**

```text
$producthero

Here is what I want to build. Help me make it real.
```

## Strict prototype acceptance

For new HTML prototypes use the [mandatory build policy](references/prototype-build-policy.md): compiled target daisyUI, explicit override only, observed CSS class checks, offline parity, theme behavior, identity and cross-screen component evidence. Existing approved stacks are preserved. See [domain component templates](templates/domain-components/README.md).
