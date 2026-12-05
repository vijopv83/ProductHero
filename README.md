# ProductHero

**From a rough idea to a product you can demonstrate, test, plan and build.**

Most product ideas do not begin with a specification. They begin with a problem, a conversation, a screenshot, an existing application or a sentence like: "We want customers to buy our products online."

ProductHero helps you turn that starting point into an interactive product prototype, a connected set of design and business artifacts, an input-driven project plan, and a handoff for building the actual application.

One standalone AI skill. No external AI skills required. Designed for Codex and other compatible agents with authorized workspace and execution tools.

**Idea → Research → Requirements → Design → Prototype → Testing → Project Planning → Actual Application → Delivery**

[Get started](#get-started) · [Follow the worked example](#follow-one-product-from-idea-to-delivery) · [Run the verified technical reference](#try-the-reference-project) · [Choose a delivery mode](#choose-your-delivery-mode) · [Full user guide](USER-GUIDE.md) · [Technical story](REFERENCE-JOURNEY.md)

## Token-efficient execution

ProductHero selects task-specific context instead of reading every module. Use Quick for minor approved edits, Standard for scoped features, Deep for complex workflows and Comprehensive for a new product, major redesign or full audit. Maintenance is reserved for skill changes. Mandatory controls and regression evidence always take precedence over token budgets. From the installed skill directory, run `python3 scripts/context_engine.py plan --mode standard --intent improve --stage build`. Retrieve selected headings or catalogue IDs rather than full large files. See [Context engine](references/context-engine.md) for examples, checkpoints and matched-token evaluation. Estimates are not measured Codex usage.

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
implementation prompt and plan. Include release, rollback, operations and
maintenance decisions. Do not deploy without explicit approval.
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

### Meet the shop owner: a jewellery business wants to sell online

Imagine a small jewellery retailer called **Aurelia Studio** (a fictional business). Its owner sells through a shop and messages, repeatedly answering questions about designs, prices, sizes and availability. Customers have no dependable way to browse products, place an order or track delivery.

The owner wants an online storefront. A product owner needs to define scope, a designer needs to make it usable, developers need precise rules, QA needs testable acceptance criteria and the project manager needs a credible plan.

**The story now has a limited executable [Aurelia Studio showcase](examples/aurelia-studio/README.md).** All sample decisions, prices, orders and estimates below are synthetic. The runnable subset is deliberately narrower than the proposed production story: simulated payments, no real tax/shipping, local identity and SQLite. The separately runnable request-review reference remains available. See the showcase CI evidence for actual checks; no production acceptance is implied.

Follow the story in sequence, or start at whichever chapter matches your current problem.

### 01 — Idea: what are we actually trying to solve?

> **Owner:** I want an e-commerce website for my jewellery business. Make it premium and easy to buy from.
>
> **ProductHero:** Who should be able to buy, and what are they buying first?
>
> **Owner:** Start with ready-to-ship earrings and pendants at fixed prices.
>
> **ProductHero:** Does each design have its own stock, or do size, finish and other variants have independent stock and prices?

That answer changes the data model, product page and checkout. ProductHero should not choose a design before understanding the product.

| Adaptive discovery | Illustrative decision |
|---|---|
| Who buys? | Retail customers, primarily mobile users |
| What is sold? | Ready-to-ship fixed-price jewellery |
| Where are orders fulfilled? | One inventory location, domestic delivery only |
| What distinguishes the shop? | Curated designs, clear product details and dependable order updates |
| What is the first release? | Catalogue, product detail, cart, checkout, orders and staff fulfilment |
| What is deferred? | Live gold-rate pricing, custom manufacture, marketplace sellers and international shipping |

If the owner says made-to-order products are essential, ask about lead times, deposit, cancellations and stock semantics. If fixed-price stock is confirmed, do not interrogate them about gold-price formulas unnecessarily.

**Success criteria:** agree on measurable goals such as checkout completion, accurate stock, payment/order reconciliation and fulfilment time. No baseline or target is assumed without evidence.

```text
$producthero

I want an online jewellery store for ready-to-ship products.
Help me discover the problem and define a practical MVP.
Ask one material question at a time. Explain the trade-offs,
reuse my answers and follow up when they expose another decision.
Do not invent business policies or build unapproved scope.
```

**Deliverables:** problem brief, personas, scope and exclusions, decision log, open questions and proposed success measures.

[Discovery workflow](workflows/01-grill-me.md) · [Requirements module](modules/01-requirements.md)

### 02 — Research: should we build, configure or buy?

> **Owner:** Wouldn't it be cheaper to use an existing e-commerce platform?
>
> **ProductHero:** Which matters more in the first release: getting online quickly, retaining control over custom workflows, or minimizing long-term cost? What is your actual operating budget?

ProductHero can compare hosted commerce, an existing commerce stack, and a custom implementation. It should investigate real alternatives only when current evidence is available, not assert that custom development is always best.

Ask about current sales volume, average order value, product photography costs, platform fees, payment processing, shipping, returns, inventory accuracy and required integrations. If the owner already has a platform, inspect its supported extension points before proposing a replacement.

An illustrative unit-economics input for a single ₹2,000 order might be:

| Assumption | Amount |
|---|---:|
| Net sales revenue, excluding tax | ₹2,000 |
| Product cost | ₹1,100 |
| Packaging | ₹80 |
| Shipping subsidy | ₹120 |
| Payment fee | ₹40 |
| Expected return-related variable cost | ₹60 |
| Contribution before acquisition and fixed overhead | ₹600 (30%) |

These figures are arithmetic examples, not sourced rates or actual business margins. Taxes, discounts, acquisition costs, refunds, fixed overhead and revenue recognition must be modelled according to the approved rules; do not confuse contribution with net profit.

```text
$producthero

Compare hosted commerce, extending an existing platform and custom build.
Research alternatives using dated sources, geography and current pricing.
Ask about volumes, costs, fulfilment, returns, budget and differentiation.
Prepare a competitor matrix, pricing assumptions, unit economics and
MVP recommendation. Show sensitivity and evidence gaps.
```

**Deliverables:** research brief, competitor/evidence matrix, customer discovery plan, alternatives, commercial model, ROI and assumptions where applicable.

[Evidence module](modules/02-evidence.md) · [Commercial toolkit](commercial/README.md) · [Calculator examples](commercial/examples/)

### 03 — Requirements: turn buying and selling into explicit rules

> **Owner:** Customers should choose a product, pay and get it delivered.
>
> **ProductHero:** What happens if two customers try to buy the last available item? When should the stock be reserved, and when should that reservation expire?

A store is not merely a catalogue. It contains business rules for money, inventory, identity, order state and fulfilment. The following are example proposals, not merchant policy.

| Decision area | Example clarification and proposed answer |
|---|---|
| Catalogue | Product, SKU, finish, dimensions, images, material and care information; each sellable variant has an SKU |
| Price | Fixed SKU price for MVP; approve currency, tax inclusion, rounding and discounts |
| Inventory | Track available and reserved quantities; reject a sale beyond availability |
| Cart | Recheck price and stock at checkout; explain changes |
| Customer | Guest checkout proposed; clarify consent, address and receipt requirements |
| Shipping | Confirm serviceable locations, fees, dispatch estimates and tracking |
| Payment | Use an approved provider; confirm success server-side, not from browser redirect alone |
| Refunds | Confirm cancellation window, return eligibility, restocking and refund approval rules |
| Staff roles | Catalogue editor, fulfilment operator and authorized refund approver; exact permissions require review |

A follow-up about payment failure leads to another decision: what happens to the stock reservation if payment times out but a valid success event arrives later? Record the policy before implementing that path. Never assume payment status or use browser totals as the authoritative amount.

A proposed order lifecycle, with payment and fulfilment tracked separately where necessary:

```mermaid
flowchart LR
    A[Cart] --> B[Validate price and stock]
    B --> C{Available?}
    C -->|No| D[Explain changes and return to cart]
    C -->|Yes| E[Pending payment]
    E --> F{Verified payment result}
    F -->|Failure or timeout| G[Retry or resolve reservation]
    F -->|Success| H[Confirmed]
    H --> I[Packed]
    I --> J[Shipped]
    J --> K[Delivered]
    H -.-> L[Cancellation or return request]
    K -.-> L
    L --> M[Reviewed refund or rejection]
```

This diagram is a proposal, not a final state machine. Late events, partial fulfilment, reservation expiry, return eligibility and refund state need explicit transition rules.

Sample traceability:

| Requirement | Feature | Screen | Test |
|---|---|---|---|
| REQ-001 — browse available products | F-001 Catalogue | UI-001 | TC-001 Filter and open product |
| REQ-002 — choose a valid SKU | F-002 Product detail | UI-002 | TC-002 Unavailable variant |
| REQ-003 — calculate cart total | F-003 Cart | UI-003 | TC-003 Price and quantity boundaries |
| REQ-004 — place order safely | F-004 Checkout | UI-004 | TC-004 Last-item contention |
| REQ-005 — verify payment | F-005 Payment | UI-005 | TC-005 Duplicate payment event |
| REQ-006 — fulfil order | F-006 Staff workbench | UI-006 | TC-006 Invalid transition |
| REQ-007 — controlled refund | F-007 Returns | UI-007 | TC-007 Unauthorized refund |

Example acceptance criteria for REQ-004: Given one unit remains, when two customers attempt to reserve it concurrently, only one valid reservation may succeed; the other receives an understandable stock message. The actual implementation must verify this under concurrency, not simply simulate it.

```text
$producthero

Define the e-commerce BRD, PRD, SRS and canonical product records.
Ask about catalogue, variants, pricing, tax, stock, reservation expiry,
checkout, payments, order state, fulfilment, refunds and permissions.
Clarify one material uncertainty at a time; capture decisions.
Produce workflow diagrams, rules, field dictionary, NFRs, backlog
and requirement-to-feature-to-screen-to-test traceability.
```

**Deliverables:** versioned product.json, approved requirements and rules, workflows, role-permission contracts, data fields, acceptance criteria, test definitions and open decisions.

[Artifact management](references/artifact-management.md) · [Output contract](references/output-contract.md)

### 04 — Design: make jewellery easy to discover and trust

> **Owner:** I want it to feel premium, but I don't want the customer to struggle to find the Buy button.
>
> **ProductHero:** Should the design emphasize browsing the collection, product craftsmanship, or fast repeat purchase? Do you have approved photography, branding and font assets?

A storefront and staff workbench have different jobs. The customer experience can use an expressive Persuade/Experience direction; the operational interface should emphasize Operate: clear status, efficient actions and data accuracy. ProductHero should propose alternatives when direction is open, not impose a luxury aesthetic on every screen.

| Screen | Design intent |
|---|---|
| Home and collections | Editorial presentation, clear category entry, factual product claims |
| Product listing | Mobile-friendly grid, search/filter, visible prices and availability |
| Product detail | Licensed imagery, variant selector, dimensions, material, care and delivery details |
| Cart | Editable quantities, clear totals, stock warnings and primary checkout action |
| Checkout | Focused steps, address validation, explicit totals, accessible errors |
| Confirmation and order tracking | Understandable payment and fulfilment status |
| Staff order workbench | Filterable queue, clear transitions, permissions and exceptions |
| Returns/refunds | Policy explanation, reason, decision and visible progress |

Example proposed brand: warm ivory, charcoal text and restrained gold accents; use system typography until an approved local font is available. Gold is an accent, not a justification for poor contrast. Ask about small-screen layouts, keyboard/focus behavior, reduced motion, image alternatives, currency formatting and loading/empty/error/disabled/permission states.

**Design artifacts are handoff material, not merely screenshots.**

| Artifact | Contents |
|---|---|
| Design brief and master | Audience, direction, brand rationale and decisions |
| Information architecture | Navigation, screen map and customer journeys |
| Wireframes and screen contracts | Layout, mobile behavior, tasks and interaction rules |
| Component contracts | Product card, variant selector, cart line, order row, validation and states |
| Editable tokens and generated CSS | Semantic palettes, typography, spacing and density |
| Theme preview | Light, Dark and Black & White where appropriate; review storefront and staff needs separately |
| Asset and font governance | Source, usage rights, notices, fallback and local embedding |
| Design trace and review | Screen/feature/test links, static contrast and missing-state checks; rendered review separately |

```text
$producthero

Design a premium, mobile-first jewellery storefront and a task-first
staff order workbench. Ask about brand, assets, devices, navigation,
information hierarchy, accessibility and density.
Propose alternatives if the visual direction is not approved.
Deliver design master, screen and component contracts, states,
tokens, CSS, typography, preview and traceability.
Use licensed assets; don't claim a font is embedded unless it is.
```

**Deliverables:** reviewed design system, screen and component inventory, tokens, CSS, theme preview and design review evidence. The native design engine generates eight files from explicit canonical design inputs and performs 18 static semantic text contrast checks; those checks are not rendered accessibility certification.

[Design artifacts](references/design-artifacts.md) · [UI kit](ui-kit/README.md) · [Palettes](references/palette-system.md) · [Typography profiles](examples/font-profiles.md)

### 05 — Prototype: let the owner experience the store

> **Owner:** Can I see a working shopping journey before I commit to the full build?
>
> **ProductHero:** Yes. Should the demo include only customer shopping, or also stock, order fulfilment and refund handling by staff?

Build the approved interactive static HTML scope, using mandatory locally compiled daisyUI, Tailwind CSS and vanilla JavaScript for new prototypes unless the owner explicitly approves another stack. Preserve the existing approved stack when extending an application.

Example walkthrough, using fictional products and in-memory or approved synthetic local data:

1. Browse the collection and filter by category or finish.
2. Open a pendant, choose an available variant and add it to the cart.
3. Change quantity and see the recalculated totals.
4. Enter a synthetic shipping address and select a simulated payment outcome.
5. Show the order confirmation or a recoverable failure.
6. Switch to the mock staff role and advance an order through fulfilment.
7. Reset synthetic data for the next demonstration.

A simulated payment must be visibly labelled. Do not collect real card details, connect a gateway, send messages, accept real orders or use production customer data. Mock role selection is not authentication.

```text
$producthero

Build the approved e-commerce mock as working interactive HTML using
compiled daisyUI, Tailwind CSS and JavaScript. Include customer and staff
journeys, realistic synthetic products, variants, stock and order states.
Simulate checkout and payment outcomes; never request real card data.
Maintain modular source and export a self-contained offline HTML file.
Test direct-file and modular HTTP behavior, reset and relevant parity.
```

**Deliverables:** runnable HTML, local assets, synthetic data, modular development source, standalone.html, build report, test evidence and optional approved public-synthetic Pages ZIP. Only supported static applications can be bundled; dependencies and asset licenses must be checked.

[Build module](modules/04-build-html.md) · [Standalone delivery](references/standalone-delivery.md) · [Verified technical mock sample](https://github.com/vijopv83/ProductHero/actions/runs/47446179235/artifacts/15901285050) (request-review, not e-commerce; Actions retention applies).

### 06 — Testing: challenge the happy path

> **Owner:** The demo looks good. Can we release it?
>
> **ProductHero:** A good-looking prototype proves neither real payments nor real stock integrity. Which checks must pass at the prototype gate, and which require a real backend and provider sandbox?

| Scenario | Prototype evidence | Actual application evidence |
|---|---|---|
| Valid shopping journey | Working synthetic cart and checkout | E2E order and persisted state |
| Out-of-stock SKU | Disabled/unavailable behavior | Server validation and concurrent reservation |
| Price changes | Clear warning and recalculated mock totals | Server repricing, tax/rounding tests |
| Payment failure or timeout | Simulated error/retry | Provider sandbox, reconciliation and recovery |
| Duplicate payment notification | Simulated explanation | Verified event replay and idempotency |
| Unauthorized staff action | Mock role visibility | Negative API authorization tests |
| Refund request | Simulated workflow | Approved policy, provider refund and ledger reconciliation |
| Mobile, keyboard and themes | Rendered browser checks | Real integrated user journey and accessibility checks |

Ask about browsers, devices, agreed performance limits, coverage, security controls and release blockers. Record actual executed results separately from authored tests. ProductHero's 100-check UI/UX catalogue and 13 delivery gates are a quality framework, not automatic certification of every store.

```text
$producthero

Audit the e-commerce prototype and execute applicable test cases.
Cover shopping, variants, inventory, cart calculations, payment simulations,
permissions, failures, mobile, keyboard, accessibility and visual regression.
Separate actual evidence from unexecuted or manual checks.
Create a detailed HTML quality report, defect list, remediation and retest.
Plan real API, concurrency, payment-sandbox and security tests separately.
```

**Deliverables:** test strategy, manual and automation cases, RTM, actual results, screenshots, quality report, defect register and readiness decision.

[Verification module](modules/05-verify.md) · [Advanced verification](references/ui-ux/advanced-verification.md)

### 07 — Project Planning: estimate delivery with evidence

> **Owner:** What will it take to build the actual online store?
>
> **ProductHero:** Which scope is approved, who is available, what are their effective working hours and rates, and which dependencies must finish before another task can start?

The following is an illustrative planning input, not an executed ProductHero forecast or a commitment. It excludes a platform selection decision, legal review, provider onboarding, production migration and launch support until those tasks are explicitly estimated.

| Work package | Role | Illustrative hours | Predecessors |
|---|---|---:|---|
| WP-01 Approved commerce scope and contracts | BA | 16 | — |
| WP-02 Storefront and staff design | Designer | 24 | WP-01 |
| WP-03 Catalogue, SKU and inventory API | Backend | 40 | WP-01 |
| WP-04 Storefront and cart | Frontend | 40 | WP-02, WP-03 |
| WP-05 Checkout, payment sandbox and order state | Backend | 48 | WP-03 |
| WP-06 Staff fulfilment and return flows | Frontend | 32 | WP-02, WP-05 |
| WP-07 Integration, negative and concurrency tests | QA | 32 | WP-04, WP-05, WP-06 |
| Total | | 232 | |

An actual forecast requires stable TASK IDs linked to canonical features, separate task estimates, calendars, effective resource capacities, hourly rates, milestone targets and explicit costs. A dependency-only CPM forecast is not the same as a resource-constrained schedule; the engine calculates both after valid inputs are supplied. No completion date or budget is implied by this sample table.

```text
$producthero

Use project-management delivery mode for the approved e-commerce scope.
Derive work packages, confirm estimates with owners, and ask for available
resource pools, rates, working calendar, holidays and milestone targets.
Calculate CPM separately from the capacity-constrained schedule.
Deliver WBS, Gantt, budget, sprint plan, milestones, RAID/RACI,
requirement-task-test links, actuals tracking and execution prompts.
Compare any change with the approved baseline; do not invent commitments.
```

**Deliverables:** project charter, schedule, WBS, Gantt, resource plan, budget, sprint allocations, RAID/RACI, milestone plan, change impact, XLSX/CSV and project/sprint execution prompts. The engine supports explicit inputs, not automatic reliable effort inference or optimal scheduling.

[Project planning guide](references/project-planning.md) · [Runnable planning fixture](templates/artifacts/product.example.json) (independent request review).

### 08 — Actual Application: replace mock behavior with real engineering

> **Owner:** The prototype is approved. Build the actual store.
>
> **ProductHero:** Are we extending an approved commerce platform, integrating existing inventory systems, or building custom services? Who approves the security and payment architecture?

The actual implementation is explicitly authorized work in the chosen product repository. ProductHero's normal build remains a static prototype. The engineering handoff is not itself a deployed commerce system.

```mermaid
flowchart LR
    A[Storefront] --> B[Commerce backend]
    S[Staff portal] --> B
    B --> C[(Product, inventory and order data)]
    B --> D[Approved payment provider]
    D --> E[Verified events]
    E --> B
    B --> F[Approved shipping integration]
    B --> G[Audit and reconciliation]
```

This is a proposed logical architecture; a hosted commerce platform may provide several of these boundaries. Confirm the actual stack, hosting, data model and responsibilities before implementing.

| Replace this in the mock | With this in the actual application |
|---|---|
| Synthetic product array | Approved catalogue and SKU persistence |
| Browser totals | Server-calculated authoritative prices and approved tax rules |
| Simulated stock | Transactional inventory reservation and expiry policy |
| Demo role switch | Actual identity, server-side roles and record permissions |
| Mock payment outcome | Approved provider integration, verified events and idempotency |
| Local order list | Persistent order state, history and reconciliation |
| Fake tracking | Authorized fulfilment/shipping integration with retry handling |

Follow-up questions include: guest vs account identity, data retention, price snapshots, handling late payment success, refunds, backup/recovery, deployment environment, accessibility and performance targets. Keep unknown policies open rather than choosing silently. Avoid handling raw card data where an approved provider-hosted approach suffices; actual compliance requirements need qualified review.

```text
$producthero

Build the actual e-commerce application, not another static mock.
Use the approved canonical definition, design, prototype, plan and tests.
Inspect the target repo and confirm the commerce architecture and
material identity, payment, inventory and security decisions.
Implement authorized vertical slices with real persistence, API validation,
server-side permissions, transactions, verified payment events, fulfilment
and refund workflows. Use approved sandbox integrations and secret management.
Run unit, integration, E2E, negative authorization, concurrency, recovery,
accessibility and performance checks. Maintain stable IDs and actual evidence.
Prepare migration, rollback and operational plans. Do not deploy without approval.
```

**Deliverables:** actual source when implemented, architecture decisions, schema/migrations, API contracts, configuration without secrets, test suite, operational readiness and rollback plan. Engineering gates E0–E5 apply from scope through acceptance. The limited [Aurelia reference](examples/aurelia-studio/README.md) implements catalogue, cart, atomic simulated checkout, local authorization, fulfilment and simulated refund; the full production architecture remains proposed.

[Actual application engineering](references/actual-application-engineering.md) · [Implementation prompt template](templates/artifacts/build-actual-application.md) · [Runnable limited technical reference](examples/review-journey/README.md) · [Detailed technical story](REFERENCE-JOURNEY.md)

### 09 — Delivery: launch responsibly and keep improving

> **Owner:** We have a working application. Who needs what before launch, and what happens after?
>
> **ProductHero:** Who signs off on business policy, security, testing, payments and fulfilment? What is the rollback trigger, and who owns incidents after launch?

The complete package should support stakeholders from the first demo through ongoing maintenance.

| Audience | Handoff |
|---|---|
| Founder/product owner | Business case, MVP decisions, roadmap, risks, launch metrics |
| BA | Canonical records, BRD/PRD/SRS, workflows and rules |
| Designer | Master, tokens, CSS, screen/component specs and review |
| Client/merchant | Offline prototype, walkthrough, UAT scenarios and unresolved decisions |
| Developer | Specifications, actual-application prompt, reviewed implementation and setup |
| QA | Cases, RTM, automation, actual evidence, defects and retest scope |
| Project manager | Charter, schedule, budget, milestones, RAID/RACI and execution prompts |
| Operations/release owner | Runbook, monitoring, backup/restore, incident contacts and rollback decisions |

Before release, review the target environment, migrations, secrets, payment sandbox evidence, order/payment reconciliation, accessibility/security checks, privacy and operational acceptance. Obtain explicit sign-off and authorization for deployment. Do not mark these complete from a mock or a generated checklist.

After release, the ongoing workflow should review agreed metrics (conversion, payment failures, stock mismatches, dispatch SLA, return/refund rates and incidents), triage defects, assess change impacts, regenerate affected artifacts and retest. Metric baselines, alert thresholds, owners, frequency and service targets must be established from actual operations; do not invent them. Monitoring infrastructure and maintenance execution require the real environment and tools.

```text
$producthero

Use complete delivery mode and prepare the launch and maintenance handoff.
Generate applicable requirements, design, quality and planning artifacts,
actual-application and execution prompts, native document exports if requested,
and a private hash-verified delivery package.
Review the approved release criteria, deployment and rollback plan,
security/privacy acceptance, monitoring, recovery and support ownership.
Define a change-control and maintenance workflow with actual evidence.
Do not publish, deploy, send customer data or claim release readiness
until authorized and the required real checks pass.
```

**Deliverables:** complete product package, walkthrough, quality evidence, release notes, acceptance and operations plans, maintenance/change procedure and explicit blockers. The native artifact generator does not itself deploy or operate a production store.

[Artifact management](references/artifact-management.md) · [Generated technical sample package](https://github.com/vijopv83/ProductHero/actions/runs/47446179235/artifacts/15899887192) (request-review, not e-commerce; Actions retention applies).

### Run Aurelia Studio yourself

[Build the complete executable showcase](examples/aurelia-studio/README.md) from its permanent source. Generate the offline HTML, modular files, canonical requirements, design, planning, commercial model, implementation prompt, quality dashboard and local backend evidence. Actual CI status is separate from this documentation.

### One story, one evolving product definition

An example logical workspace:

```text
aurelia-store/
  product.json                # reviewed canonical scope and decisions
  research/                   # sources, alternatives and assumptions
  design-system/              # design master, tokens and contracts
  site/                       # maintainable static mock
  dist/standalone.html        # offline demo
  artifacts/                  # generated specs, design, RTM, planning, prompts
  office/                     # optional native documents
  application/                # real code only after explicit engineering approval
  tests/                      # actual executable suites
  evidence/                   # executed results and unresolved gaps
  operations/                 # approved runbooks, rollback and maintenance plans
  delivery.zip                # explicit reviewed private attachments
```

This is an illustrative organization, not an automatic inventory. Native canonical outputs are flat and manifest-verified; keep them intact until verification. Actual runtime code, deployment and operational artifacts depend on authorized engineering scope.

## Try the reference project

The verified technical reference is a small independent request-review application, separate from the jewellery store above. It demonstrates real mock-to-API/persistence mechanics, artifact generation and planning. The e-commerce story has its own limited executable [showcase](examples/aurelia-studio/README.md); this older technical reference remains available as an independent example. The technical example is available as code, not only as a suggested prompt. Use a local authorized checkout, fresh output directories and a synthetic database. Install the approved prerequisites for the tasks you run; Python 3.12 and Node 22 are used in CI.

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

## New prototype build policy

New HTML prototypes use locally compiled daisyUI by default and as an acceptance requirement unless explicitly overridden by the owner. The strict gate checks actual pinned target compilation, missing observed CSS classes, local/offline parity, state and function across three themes, rendered identity and comparable components. It does not prove unexecuted dynamic states or replace human design/accessibility review. Preserve existing approved stacks. See [build policy and example](references/prototype-build-policy.md) and [domain component templates](templates/domain-components/README.md).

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

Suppose the jewellery store owner now requests split shipments and partial refunds. ProductHero should first ask: Which order lines can ship separately? How are shipping fees, discounts and taxes allocated? What is the refund limit? What happens to in-flight orders? Which staff roles approve exceptions? Which rules are approved?

It then maps the proposed change to requirement, business rule, screen, component, feature, test, task and release impacts; preserves stable IDs; regenerates affected records; verifies actual source dependencies and runs relevant regression. Compare the new canonical snapshot to the previous baseline. Recalculate project dates and costs only from reviewed planning inputs.

```text
$producthero
Add split shipments and partial refunds to the approved store.
Inspect actual source and clarify allocation rules, provider behavior,
in-flight orders, inventory changes, refund limits and permissions.
Show impacted requirements, design, source, tests, tasks and budget.
After approval implement the change, preserve existing features,
regenerate affected artifacts and execute protected regression.
```

[Project intelligence](references/project-intelligence.md) · [Capability preservation](references/capability-preservation.md)

## One skill, many product disciplines

ProductHero contains **136 capability contracts**, **76 selectable guidance packs** (28 industries, 12 BFSI overlays, 20 Fund Administration overlays, 16 business modules), 19 specialist responsibility contracts, four design modes, 18 design directions, ten palettes and six on-demand lifecycle modules. These are guidance contracts and local tools, not separate autonomous agents or completed products.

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
| Independent behavioral evaluations | 0/136 recorded; not independently accepted |

At review time the endurance job was still in progress; see the linked run for its current status. These tests are bounded synthetic evidence, not a production-readiness claim, complete security verification, full accessibility acceptance or proof that an agent follows every instruction. A production pilot, actual environment-specific acceptance and independent behavioral evaluation remain separate. Review [VALIDATION.md](VALIDATION.md), [registry](capabilities/registry.json) and [review records](capabilities/review.json).

**Keep private work private.** No confidential source, real customer data, credentials or proprietary assets in public examples. Mock security is not real security; mapped test definitions are not executed results.

## Explore more

[Skill instructions](SKILL.md) · [Full user guide](USER-GUIDE.md) · [Examples](examples/README.md) · [Templates](templates/) · [References](references/) · [Local utilities](scripts/) · [License](LICENSE) · [Attribution](ATTRIBUTION.md)

**Start with the problem. Clarify the decisions. Build something that works. Verify it. Carry the same product definition into the actual application.**
