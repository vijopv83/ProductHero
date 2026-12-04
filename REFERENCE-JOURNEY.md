# ProductHero — independent request-review technical journey

This is the previous flagship worked story, preserved as a technical companion to the [e-commerce README](README.md).

**From a rough idea to a product you can demonstrate, test, plan and build.**

Most product ideas do not begin with a specification. They begin with a problem, a conversation, a screenshot, an existing application or a sentence like: "We need a better way to manage approvals."

ProductHero helps you turn that starting point into an interactive product prototype, a connected set of design and business artifacts, an input-driven project plan, and a handoff for building the actual application.

One standalone AI skill. No external AI skills required. Designed for Codex and other compatible agents with authorized workspace and execution tools.

**Idea → Research → Requirements → Design → Prototype → Testing → Project Planning → Actual Application → Delivery**

[Get started](#get-started) · [Follow the worked example](#follow-one-product-from-idea-to-delivery) · [Try the actual example](#try-the-reference-project) · [Choose a delivery mode](#choose-your-delivery-mode) · [Full user guide](USER-GUIDE.md)

## Get started

Install the entire skill in Codex, using a new destination:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/vijopv83/ProductHero.git ~/.agents/skills/producthero
```

Open your product workspace in Codex. Provide the files you already have and send this **in the conversation**, not the shell:

```text
$producthero

Here is my product idea: [describe the problem, users and goal].

Guide me through the complete product journey.
Ask one material clarification at a time. Explain why it matters,
offer practical options and record my decisions. Reuse known answers.
Ask follow-up questions when a decision exposes another material gap.

Research the market if needed. Confirm the scope and business rules.
Design and build a working interactive HTML prototype.
Test the agreed workflows and produce actual evidence.
Generate the applicable design, requirements, QA and project planning artifacts.
When I approve the engineering handoff, prepare the actual-application
implementation prompt and plan. Do not deploy without explicit approval.
```

You do not have to answer a large questionnaire before seeing progress. ProductHero should ask deeper questions when risk or ambiguity warrants it, propose assumptions when appropriate, and proceed with confirmed work. A clear, approved task does not require repeated discovery. The actual application and any external deployment are separately scoped decisions.

For updates, check the branch and local edits first. If your installation is on main and has no conflicting edits:

```bash
cd ~/.agents/skills/producthero
git status
git branch --show-current
git pull --ff-only origin main
```

For project-only installation, use the product's `.agents/skills/producthero/` folder. Other compatible agents and ChatGPT Projects can use the authorized complete skill folder as context; native invocation and execution depend on the host. Restart the Codex session if needed. See the [user guide](USER-GUIDE.md#get-started).

## Follow one product from idea to delivery

### Meet the use case: independent request approval

Imagine an operations team that currently receives requests through email and spreadsheets. They need a single place for makers to submit requests, independent reviewers to approve or reject them, and everyone to understand the outcome.

This is our **synthetic reference use case**, not a real client's data or a market research finding. The repository contains a runnable mock, a canonical sample definition, a local real HTTP/SQLite application and executed CI tests. The conversations below are illustrative examples of how an agent should clarify decisions, not a recorded user interview or actual approval.

### 01 — Idea: start with the problem

> **You:** I want to build a request approval application. People should submit requests and someone should approve them.

ProductHero does not start by choosing a dashboard template. It first establishes what problem the application should solve.

| ProductHero asks | Example answer | Why it matters |
|---|---|---|
| Who submits requests? | Operations staff, acting as makers | Defines the primary user |
| Who makes the decision? | A separate reviewer | Defines independence |
| What problem exists today? | Requests are difficult to track in email | Sets the product objective |
| Which request type comes first? | A simple amount-based request | Limits the MVP |
| What should success look like? | Every submission has a visible decision and recorded history | Defines a measurable outcome |
| What is out of scope? | Payments, external integrations and production rollout | Prevents scope creep |

A follow-up might be: "Does independent reviewer mean a different person, a distinct role, or both?" The example adopts separate maker/reviewer identities and roles; it does not infer an institution's actual policy.

**Output:** problem brief, stakeholder map, scope, open questions, decision log and initial success criteria.

```text
$producthero
Discover this idea. Ask me one important question at a time.
Separate known facts, proposed decisions and unknowns.
Propose a small MVP and explain the trade-offs.
Do not build until material scope and rules are agreed.
```

[Discovery workflow](workflows/01-grill-me.md) · [Requirements module](modules/01-requirements.md)

### 02 — Research: decide whether it is worth building

> **You:** Should we build our own approval application or use an existing workflow tool?

Now ProductHero helps compare alternatives rather than assuming that software development is the answer. It can research competitors, identify differentiation, validate customer demand and calculate commercial scenarios.

Questions to clarify:

- Is the application for an internal team or a commercial SaaS product?
- Which workflow tools are already available, and what exactly is missing?
- How many requests, users and teams are expected?
- What is the current time or cost per request? How will it be measured?
- What are the budget, integration, data residency and audit constraints?
- Which mandatory controls would rule out an alternative?

For the reference project, the assumed objective is to learn how an independent approval workflow works. No market sizing, competitor claim, measured customer ROI or purchasing decision has been established.

For a commercial product, ProductHero can create a dated evidence register, competitor matrix, TAM/SAM/SOM assumptions, pricing hypotheses, unit economics, break-even and customer ROI calculations, sensitivity cases and MVP prioritization. Supplied figures and hypotheses must remain separate from sourced facts.

```text
$producthero
Compare building this request workflow with using existing tools.
Ask about users, transaction volumes, current costs and mandatory controls.
Use dated sources for competitor claims. Show assumptions separately.
Recommend a validation experiment and an MVP decision; do not invent ROI.
```

**Output:** research brief, customer discovery plan, alternatives, evidence, assumptions, commercial model and build-versus-buy decision.

[Research module](modules/02-evidence.md) · [Commercial toolkit](commercial/README.md) · [Runnable calculator examples](commercial/examples/)

### 03 — Requirements: make the behavior explicit

> **You:** We need a maker and a checker. The checker should be able to reject a request.

That sounds clear until ProductHero asks what happens outside the happy path.

| Question | Reference answer / decision |
|---|---|
| Can the maker approve their own request? | No |
| Can a reviewer submit requests? | No, under this example's separate roles |
| Who can view a maker's requests? | That maker and the reviewer; not an unrelated maker |
| What is required to reject? | A nonblank reason |
| What happens after approval? | The request is no longer eligible for a second decision |
| Can a rejected request be corrected and resubmitted? | Proposed in the canonical workflow; not implemented in the reference |
| Which amount precision and limits apply? | Local reference accepts positive integer minor units up to 100,000,000; actual business limits require approval |
| What real identity provider, retention and hosting policies apply? | Unresolved; confirm before production work |

A question about rejection may expose another: "Should a correction replace the original request or create a linked version?" ProductHero records this as an open decision instead of silently implementing either approach.

The [canonical product definition](templates/artifacts/product.example.json) connects stable IDs:

| Requirement | Feature | Screen | Test |
|---|---|---|---|
| REQ-001 — valid submission | F-001 | UI-001 | TC-001 — successful submit |
| REQ-002 — independent decision | F-002 | UI-001 | TC-002 — deny maker approval |

BR-001 records independent approval and the rejection reason. The sample records are proposed, not real stakeholder approvals.

```mermaid
flowchart LR
    A[Enter request] --> B{Valid input?}
    B -->|No| C[Show validation]
    C --> A
    B -->|Yes| D[Submitted]
    D --> E{Independent reviewer decision}
    E -->|Approve| F[Approved]
    E -->|Reject with reason| G[Rejected]
    G -.-> H[Correction and resubmission: unresolved]
```

This is the illustrative workflow; the runnable reference submits directly and does not persist a Draft state or implement resubmission.

```text
$producthero
Define BRD, PRD, SRS, workflows, roles, rules, field definitions and
acceptance criteria. Use stable IDs. Ask follow-up questions about
permissions, exceptions, data precision, history, integration and NFRs.
Keep unapproved or unresolved rules explicit. Map requirements to tests.
```

**Output:** reviewed product definition, specifications, workflows, rules, roles, backlog, test definitions, risks and decisions.

[Canonical artifact engine](references/artifact-management.md) · [Output contract](references/output-contract.md)

### 04 — Design: decide how people will use it

> **You:** Make it look like a professional enterprise application, not a landing page.

ProductHero chooses task-first design. The maker needs a simple submission form; the reviewer needs a queue, request details and decision actions. A rejected request must show its reason; denied actions must not look available.

Before choosing colours or components, ask:

- Desktop, mobile or both? Sidebar, top navigation or a compact workspace?
- Is this a dense operations queue or a low-frequency approval form?
- Which data and decisions must remain visible without scrolling?
- What happens when the queue is empty, loading, read-only or unavailable?
- Are there approved brand colours, fonts, accessibility targets and component standards?
- Should appearance support Light, Dark and Black & White? Which design choices may change?

The canonical sample describes UI-001 and CMP-001, a comfortable task-first design, system fonts and three semantic palettes. It specifies eight screen states, including permission denied and error. These are design contracts, not proof that the reference implements every state or theme.

| Design artifact | Why it is useful |
|---|---|
| Design master and rationale | Agreed visual direction and decision history |
| Screen map, layouts and wireframes | Navigation and task flow |
| Screen and component contracts | Anatomy, behavior, keyboard and responsive rules |
| Theme tokens JSON and CSS | Consistent editable design values |
| Typography and brand guidelines | Visual hierarchy and asset governance |
| State matrix | Loading, empty, error, disabled and permission states |
| Theme preview and design traceability | Review appearance and link screens to requirements |
| Design review | Static contrast and coverage gaps; actual rendered checks separately |

```text
$producthero
Design the maker and reviewer experience before coding.
Ask about brand, information density, devices, navigation, typography
and accessibility. Compare materially different directions if needed.
Create screen contracts, component specs, states, semantic tokens,
three themes and a design preview. Reuse approved components.
```

**Output:** design artifacts, not just a screenshot. The native generator creates eight design files from explicit inputs and checks 18 semantic text contrast pairs. System fonts are the offline default; named font profiles do not mean font files are embedded.

[Design artifact guide](references/design-artifacts.md) · [Design system starter](starter/design-system/) · [UI kit](ui-kit/README.md) · [Palette system](references/palette-system.md) · [Typography profiles](examples/font-profiles.md)

### 05 — Prototype: make it work before building the backend

> **You:** I want to show my stakeholders something they can actually use.

ProductHero now builds an interactive static HTML application rather than a collection of screen images. For a new approved prototype it prefers locally compiled daisyUI, Tailwind CSS and vanilla JavaScript; it preserves an existing approved stack.

In the reference mock you can:

1. Select the Maker role, enter 100 minor units and submit.
2. Switch to Reviewer, inspect the Submitted request and approve or reject.
3. Observe the changed status and reset the synthetic data to repeat the demo.

The role selector and records are simulated. They are not a login system or real business persistence. The mock implements a small subset of the design and workflow contracts.

```text
$producthero
Build the approved mock with daisyUI, Tailwind and JavaScript.
Use realistic synthetic records and working forms, validation,
role-based actions and rejection reasons. Preserve approved design.
Keep modular source and deliver a self-contained offline HTML file.
Include build metadata and parity verification; do not use runtime CDN.
```

**Output:** modular HTML/CSS/JS, standalone.html, build report, verification report and optionally a Pages-ready ZIP after public-synthetic approval.

[Reference mock source](examples/review-journey/mock/index.html) · [Standalone delivery engine](references/standalone-delivery.md) · [Build module](modules/04-build-html.md)

[Download the tested reference mock and parity evidence from CI](https://github.com/vijopv83/ProductHero/actions/runs/47446179235/artifacts/15901285050) (subject to Actions retention).

### 06 — Testing: prove the agreed behavior

> **You:** The screen works in my demo. What happens if someone tries to bypass the rules?

ProductHero builds a test plan around requirements and failure paths rather than just checking whether pages open.

| Scenario | Expected result | Evidence boundary |
|---|---|---|
| Submit a valid amount | Submitted request | Mock parity and real API/browser tests |
| Maker attempts approval | Denied | Real API test; mock is not security |
| Reviewer rejects without a reason | Denied | Real API test |
| Unrelated maker reads records | Does not see the other maker's request | Real API test |
| Reviewer repeats a final decision | Conflict; no second decision | Real API test |
| Offline demo | Same exercised behavior as modular HTTP version | Chromium parity test |
| Persisted decision and history | Stored in SQLite, visible after refresh | Real integration/browser tests |

Ask which browsers, devices, role combinations, security boundaries, performance limits and accessibility targets matter. Check protected regression before and after changes. Do not treat a score as permission to ignore blockers.

```text
$producthero
Audit the existing prototype and test its approved workflows.
Cover role, negative, boundary, responsive, accessibility, visual
and regression cases as applicable. Run the available tests.
Generate actual evidence and an HTML quality report. Separate
PASSED, FAILED, BLOCKED, NOT RUN, SKIPPED and MANUAL checks.
```

**Output:** test strategy, test cases, RTM, executable checks, screenshots, defect records, remediation/retest and quality report. Native tooling includes a 100-check UI/UX catalogue, 13 delivery gates, visual comparisons and selected browser evidence. Full accessibility and security acceptance require separate appropriate testing.

[Verification module](modules/05-verify.md) · [Advanced verification](references/ui-ux/advanced-verification.md) · [CI benchmark sample](https://github.com/vijopv83/ProductHero/actions/runs/47446179235/artifacts/15900138922)

### 07 — Project Planning: turn scope into a delivery forecast

> **You:** Now tell me how long the actual application will take and how much it will cost.

ProductHero asks for the inputs that make a schedule defensible. It does not estimate cost from the number of screens.

- What is the approved engineering scope? Who owns each work package?
- What are the estimates, predecessors and effective daily capacities?
- What is the start date, working calendar, holidays and sprint length?
- What are the resource rates, additional costs and contingency?
- Which milestone dates are targets versus commitments?
- How will actual progress and changes be reported?

The canonical example includes explicit synthetic task estimates, two resource pools, a holiday and cost rates.

| Task | Effort | Forecast dates |
|---|---:|---|
| TASK-001 — implement submit | 16 h | Jan 4–5, 2027 |
| TASK-002 — implement review (PERT 4/8/12 h) | 8 h | Jan 7, 2027 |
| TASK-003 — verify submit | 4 h | Jan 7, 2027 |
| TASK-004 — verify reviewer restrictions | 4 h | Jan 8, 2027 |

With Jan 6 treated as a holiday in this fixture, the dependency-only critical path is 3 workdays; the resource-constrained forecast is 4 workdays. Engineering uses 8 effective hours/day at ₹1,000/hour, QA 4 at ₹600/hour. Total effort is 32 hours. The calculated budget is ₹32,780, including ₹1,000 other cost and 10% contingency. These are synthetic planning inputs, not a quote, approved commitment or real project estimate.

```text
$producthero
Use project-management delivery mode. Derive task candidates from
the approved features and confirm estimates, dependencies, capacity,
calendar and rates. Calculate CPM and resource forecast separately.
Generate WBS, Gantt, milestone, sprint, budget, RAID, RACI, traceability,
planned/actual tracking and project/sprint execution prompts.
```

**Output:** project charter, plan JSON, schedule and resource CSV/XLSX, dependency matrix, Gantt HTML, budget, milestone/sprint plan, RAID/RACI and baseline change impact. The engine calculates from explicit inputs; it does not provide optimal resource scheduling or automated effort inference.

[Project planning guide](references/project-planning.md) · [Synthetic planning input](templates/artifacts/product.example.json)

### 08 — Actual Application: replace simulated behavior with real engineering

> **You:** The demo is approved for the next stage. Build the real application.

At this stage the agent must stop treating the mock as the system of record. ProductHero's default is still a static prototype; actual-application engineering is opt-in, in an authorized repository with reviewed scope and tools.

Clarify again before committing to architecture:

- Is there an existing stack, database or approved hosting platform?
- Which identity provider, session policy, tenant and record-level permissions apply?
- Which operations need transactions, idempotency, audit events and recovery?
- What data retention, encryption, migration and integration policies apply?
- What performance and operational targets must be measured?
- Who approves the release, security review, rollback and deployment?

The example is deliberately limited: local Python HTTP server, HTML frontend, SQLite storage and simple local Basic authentication with server-side maker/reviewer roles. The actual application has real API calls rather than simulated role switching.

```mermaid
flowchart LR
    A[Browser UI] --> B[HTTP API]
    B --> C[Server authorization and validation]
    C --> D[SQLite requests]
    C --> E[Transactional history]
```

| Mock | Actual local reference |
|---|---|
| Demo role selector | Authenticated local identities |
| In-memory requests | SQLite persisted records |
| Simulated submit | POST /api/requests |
| Simulated approve/reject | POST /api/decision |
| UI-only visibility | Server-side role and record checks |
| Reset synthetic demo | Actual test databases created for isolation |

```text
$producthero
Use the approved product definition, design artifacts, prototype,
test cases and implementation prompt to build actual vertical slices.
Inspect the target repository and confirm material architecture and
security decisions. Implement real APIs, data, authorization, business
transactions and tests. Preserve approved behavior and report gaps.
Do not deploy or use production credentials without separate approval.
```

**Output:** runnable source, reviewed architecture decisions, API and data contracts, setup, tests and evidence. The engineering workflow covers E0–E5 from scope through release acceptance. A full production system also requires real identity, TLS, tenant isolation where applicable, operations, backup/recovery, migrations and security acceptance. These are not certified by the local reference.

[Actual application engineering workflow](references/actual-application-engineering.md) · [Implementation prompt](templates/artifacts/build-actual-application.md) · [Runnable reference application](examples/review-journey/README.md)

### 09 — Delivery: give everyone the right artifacts

> **You:** I need one package for the client, developers, testers and project manager.

ProductHero connects artifacts to stable IDs and a versioned canonical snapshot. It can regenerate and verify deterministic outputs, compare revisions and identify candidate change impacts. Semantic business accuracy and actual source behavior still require review.

| Audience | What they receive |
|---|---|
| Product owner / BA | Brief, requirements, workflows, business rules, decisions and backlog |
| Designer | Master, tokens, CSS, screen/component contracts, preview and review |
| Client | Interactive offline HTML, walkthrough, UAT scenarios and open decisions |
| Developer | Specifications, design, fields, integration assumptions and actual-application prompt |
| QA | Test strategy, cases, RTM, evidence, defects and retest scope |
| Project manager | Charter, WBS, estimates, resource forecast, Gantt, cost, RAID/RACI |
| Engineering lead | Actual source when explicitly implemented, tests, setup and release/rollback decisions |

```text
$producthero
Use complete delivery mode. Generate applicable specifications,
design and planning artifacts, test cases and traceability,
implementation and execution prompts, and a searchable documentation portal.
Export DOCX, XLSX, PDF and PPTX if requested and supported.
Verify the canonical outputs and package only reviewed private attachments.
Show actual test results, remaining gaps and release decision.
```

**Output:** canonical artifact folder, optional native Office/PDF exports, private ZIP and hash inventory. The ZIP does not automatically gather the whole workspace. Explicitly approve each attachment, including source, mock and evidence. No public hosting, GitHub release or application deployment without authorization.

[Artifact engine](references/artifact-management.md) · [Download the generated design, planning and Office sample](https://github.com/vijopv83/ProductHero/actions/runs/47446179235/artifacts/15899887192) (subject to Actions retention).

## Try the reference project

The example is available as code, not only as a suggested prompt. Use a local authorized checkout, fresh output directories and a synthetic database. Install the approved prerequisites for the tasks you run; Python 3.12 and Node 22 are used in CI.

**1. Generate and inspect the complete product artifacts** (from the ProductHero root):

```bash
python scripts/artifact_engine.py generate templates/artifacts/product.example.json /tmp/ph-story-docs --mode complete
python scripts/artifact_engine.py verify templates/artifacts/product.example.json /tmp/ph-story-docs
python scripts/capability_cookbook.py --out /tmp/ph-story-cookbook.html
```

Open /tmp/ph-story-docs/portal.html, design-preview.html and gantt.html. The portal and workbook are derived records, not proof that tests have run. Optional native exports use the pinned requirements-artifacts.txt:

```bash
python -m pip install -r requirements-artifacts.txt
python scripts/export_artifacts.py /tmp/ph-story-docs /tmp/ph-story-office
python scripts/artifact_engine.py package /tmp/ph-story-docs /tmp/ph-story-delivery.zip
```

Office and PDF files require visual review; PDF currently has a limited character set. The ZIP command packages the generated docs; include additional files using the approved attachment manifest described in the artifact guide.

**2. Compile the mock and test offline parity:**

```bash
cd ui-kit
# If a reviewed package-lock.json exists, use npm ci; otherwise npm install.
npm install
cd ..
python scripts/standalone_delivery.py examples/review-journey/mock /tmp/ph-story-mock --version synthetic-1
python -m pip install -r starter/requirements-dev.txt
python -m playwright install chromium
python scripts/verify_standalone.py /tmp/ph-story-mock examples/review-journey/mock-parity.json /tmp/ph-story-mock/verification-report.json
```

Use the platform-specific browser prerequisites if needed. Open /tmp/ph-story-mock/standalone.html directly.

**3. Execute and run the actual local application:**

```bash
cd examples/review-journey
python -m unittest -v test_app.py
python browser_test.py
python app.py --db /tmp/ph-story.sqlite --port 8765
```

Open http://127.0.0.1:8765. Use the random credentials printed locally and separate browser profiles for maker/reviewer. Do not expose this example outside localhost. See the [reference walkthrough](examples/review-journey/README.md) for exact scope and limitations.

## Choose your delivery mode

Modes select the derived artifact scope; they do not independently authorize implementation, deployment or edits.

| Mode | Main output |
|---|---|
| experiment | Lightweight exploration and test/trace records |
| client-demo | Demonstration, workflows, screen and design artifacts |
| mvp | Prioritized product requirements, rules, scope and design |
| developer | Specifications, design and actual-application handoff |
| qa | Tests, traceability, role/rule records and engineering handoff |
| project-management | Explicit-input planning and execution artifacts |
| complete | All applicable canonical artifacts; missing inputs reported |

Request the HTML separately if the task is not a build. Generate only the applicable artifacts for small changes. The optional terminal questionnaire `python3 scripts/configure.py --extended` can help select tasks, domains, design choices and artifact delivery preferences.

## Start anywhere — you do not have to start with an idea

| Starting point | Try asking ProductHero |
|---|---|
| Screenshot or sketch | Recreate the visible design; clarify hidden workflows and permissions before inventing them |
| Sample HTML | Inspect its local assets and reuse approved patterns; build the requested workflow |
| Existing application | Inspect actual source and baseline; add the approved feature and protect existing behavior |
| Broken or inconsistent UI | Audit read-only; show reproducible findings, then fix authorized issues and retest |
| Working prototype | Generate the complete applicable handoff and plan actual engineering |
| New business question | Research, explain, teach, compare alternatives or run a disposable experiment without altering source |

The [full user guide](USER-GUIDE.md) preserves the detailed prompts, domain catalogue, aliases, design modes, supported patterns and tools. The [example library](examples/README.md) provides additional scenarios for NBFC audit, fund administration, CRM, jewellery, HRMS, Vision AI, planning and commercial analysis. Those scenario prompts are not claims of completed applications.

## What happens when requirements change?

Suppose the operations owner now asks for a second reviewer above a threshold. ProductHero should first ask: What threshold? Which roles? Is approval sequential? What happens to in-flight requests? Who can override? Which rules are approved?

It then maps the proposed change to requirement, business rule, screen, component, feature, test, task and release impacts; preserves stable IDs; regenerates affected records; verifies actual source dependencies and runs relevant regression. Compare the new canonical snapshot to the previous baseline. Recalculate project dates and costs only from reviewed planning inputs.

```text
$producthero
Add a second reviewer above an approved amount threshold.
First inspect the existing application and clarify the threshold,
approval sequence, in-flight cases and permissions.
Show impacted requirements, design, source, tests, tasks and budget.
After approval implement the change, preserve existing features,
regenerate affected artifacts and execute protected regression.
```

[Project intelligence](references/project-intelligence.md) · [Capability preservation](references/capability-preservation.md)

## One skill, many product disciplines

ProductHero contains **135 capability contracts**, **76 selectable guidance packs** (28 industries, 12 BFSI overlays, 20 Fund Administration overlays, 16 business modules), 19 specialist responsibility contracts, four design modes, 18 design directions, ten palettes and six on-demand lifecycle modules. These are guidance contracts and local tools, not separate autonomous agents or completed products.

| Discipline | Explore |
|---|---|
| Product and business analysis | [Requirements](modules/01-requirements.md), [domain composition](references/domain-composition.md) |
| Market and commercial strategy | [Research](modules/02-evidence.md), [commercial toolkit](commercial/README.md) |
| UI/UX and brand | [Design](modules/03-design.md), [UI kit](ui-kit/README.md), [expressive design](references/expressive-design.md) |
| Development and prototyping | [Build](modules/04-build-html.md), [runtime](prototype-runtime/README.md), [enterprise components](references/enterprise-components.md) |
| Quality engineering | [Verify](modules/05-verify.md), [UI/UX execution](references/ui-ux/execution.md) |
| Planning, documentation and handoff | [Deliver](modules/06-deliver.md), [artifact management](references/artifact-management.md), [project planning](references/project-planning.md) |
| Actual engineering | [Opt-in engineering workflow](references/actual-application-engineering.md) |
| Learning and continuing work | [Workflows](workflows/), [handoff templates](templates/handoffs/) |

Search all contracts and their expected behavior in the [capability cookbook](examples/capability-cookbook.md) and [coverage mapping](examples/capability-coverage.json). The full [domain catalogue](domains/catalog.json) lists all packs. Conversational aliases are not registered shell or host commands; use plain language where needed.

## Evidence, not promises

The integrated implementation tested in [CI run 47446179235](https://github.com/vijopv83/ProductHero/actions/runs/47446179235) passed core, browser regression, advanced accessibility benchmark, standalone delivery and artifact-management jobs. This run tested the code integrated by PR #9; the README change itself does not constitute new execution evidence.

| Verified in that run | Result |
|---|---|
| Reference mock modular/offline parity | Passed, selected submit/review path |
| Real local HTTP/SQLite integration | 2/2 tests passed |
| Actual application Chromium approval workflow | Passed |
| Artifact / project planning / design tests | 8/8, 9/9 and 5/5 passed |
| Canonical artifact consistency | 48 files verified |
| DOCX / XLSX / PDF / PPTX | 4/4 generated and reopened |
| Capability-to-cookbook structural mapping | 135/135 |
| Independent behavioral evaluations | 0/135 recorded; not independently accepted |

At review time the endurance job was still in progress; see the linked run for its current status. These tests are bounded synthetic evidence, not a production-readiness claim, complete security verification, full accessibility acceptance or proof that an agent follows every instruction. A production pilot, actual environment-specific acceptance and independent behavioral evaluation remain separate. Review [VALIDATION.md](VALIDATION.md), [registry](capabilities/registry.json) and [review records](capabilities/review.json).

**Keep private work private.** No confidential source, real customer data, credentials or proprietary assets in public examples. Mock security is not real security; mapped test definitions are not executed results.

## Explore more

[Skill instructions](SKILL.md) · [Full user guide](USER-GUIDE.md) · [Examples](examples/README.md) · [Templates](templates/) · [References](references/) · [Local utilities](scripts/) · [License](LICENSE) · [Attribution](ATTRIBUTION.md)

**Start with the problem. Clarify the decisions. Build something that works. Verify it. Carry the same product definition into the actual application.**
