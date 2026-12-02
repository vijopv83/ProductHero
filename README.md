# Product Prototype OS v1.3.1 — Agent Workflow & Discovery Upgrade

A modular, portable skill and project scaffold for validating business opportunities, turning requirements into researched product plans, designing versioned interactive static HTML prototypes, simulating users and producing traceable delivery evidence.

It combines the earlier Product Prototype Architect and Static Enterprise Design packages, adds a structured commercial intelligence engine, and integrates design-intelligence workflows from UI UX Pro Max and other documented design-agent practices as optional external references. Upstream code and datasets are **not** bundled.


## What changed in v1.3.1

This maintenance release adds a modular discovery, decision-mapping and agent-collaboration layer while preserving the v1.3 commercial engine and v1.1/v1.2 design system.

- Added `/grill-me` for progressive, user-led requirement and decision interviews.
- Added `/wayfinder` for multi-session decision maps with local Markdown fallback.
- Strengthened `/research` with primary-source citations, explicit scope/stop criteria, source freshness and a no-recursive-delegation guard.
- Split disposable `/experiment` artifacts from durable stakeholder `/prototype` walkthroughs.
- Added `/to-questionnaire` for targeted client/domain-expert information requests.
- Added `/handoff` for portable context transfer with secret redaction and canonical artifact links.
- Added `/teach` for sustained, cited manager/product learning and `/wait-what` for user-triggered plain-English explanations.
- Added `/writing-for-agents` to reduce instruction duplication through progressive disclosure and behavior-preserving pruning.
- Added nine workflow modules, templates, starter workspaces and 12 behavioral evaluation scenarios.
- Refactored the master skill into a task router; detailed commercial, design and domain methods remain in on-demand references.

## What changed in v1.3

This release is the Commercial Intelligence milestone. Presales Intelligence (POC proposal automation, sales qualification, order-conversion workflows and sales collateral) remains a planned v1.4 milestone; the optional presentation briefs already in the package are not a complete presales engine.


- Added a commercial intelligence operating method separating problem validity, demand, solution feasibility, commercial viability and strategic fit.
- Added behavior-based customer discovery, sampling guidance, interview templates and explicit safeguards against fabricated research or hypothetical willingness-to-pay claims.
- Added competitor/substitute research, source/date tracking, bottom-up TAM/SAM/SOM and buyer/procurement mapping.
- Added pricing and packaging analysis plus pricing experiment design.
- Added dependency-free unit economics and customer ROI calculators with visible assumptions, formulas and limitations.
- Added evidence-gated viability assessment; failed or unknown critical gates override numeric scores.
- Added RICE-style discretionary feature prioritization; mandatory legal, regulatory, security, safety, audit and core controls remain protected.
- Added commercial lenses for BFSI, Private Equity/VC, Hedge Funds and Vision AI.
- Expanded specialist responsibility contracts from 16 to 19 and added commercial deliverables.

## What changed in v1.2

- Added a design-engineering workflow inspired by UI Craft, tasteful-ui and vendor-neutral UI/UX agent orchestration patterns.
- Added progressive UX discovery interviews and evidence-led synthesis.
- Added design modes: discover, shape, craft, redesign, critique-only, adapt, unhappy-states, polish and finalize.
- Added design knobs for craft, motion, visual density and design variance with enterprise defaults.
- Added three-direction exploration for genuinely open design choices and a composition specification before substantial implementation.
- Added heuristic UX critique, persona walkthroughs, a separate deterministic static UI hygiene checker and anti-generic UI catalogue.
- Added task-plan governance, workflow compliance reporting and read-only independent review guidance.
- Added a standalone design workbench preview.

## What changed in v1.1

- Product-aware design-system generation, not just generic UI rules.
- Optional UI UX Pro Max integration with explicit query, verification and safe persistence rules.
- Three-layer design tokens: primitive → semantic → component.
- Machine-readable `tokens.json`, generated `tokens.css`, contrast/token validator and static theme preview.
- Master design system plus page-specific overrides; existing decisions are not force-overwritten.
- Stronger UX checks for accessibility, touch/keyboard behavior, responsive reflow, forms, navigation, charts, icons and motion.
- Mandatory Light, Black & White (`mono`) and Dark theme parity.
- Domain-specific layout patterns for BFSI, PE/fund administration, hedge funds and Vision AI.

## Use the skill

### ChatGPT Project

1. Extract the archive.
2. Create a dedicated ChatGPT Project.
3. Add `SKILL.md`, `references/`, the relevant `domains/` files, `commercial/` when assessing an opportunity, and project source files.
4. In Project instructions, ask ChatGPT to follow `SKILL.md` and read the relevant references before changing the project.
5. Keep the canonical project, approved baseline, design-system files and decisions in Git. Do not rely on chat history as the only project memory.

The package does not install a native skill into your ChatGPT account. Attach the instructions and files to the Project or use them in a compatible coding-agent environment.

### Codex or compatible coding-agent runner

Place the skill folder in a supported skill location or open the folder and explicitly instruct the agent to read `SKILL.md`. Keep the project's `AGENTS.md`, source files, tests, design system and approvals in the repository. Independent specialist agents are optional; the skill works sequentially when parallel agents are unavailable.

## Optional design-engineering references

This package adapts workflow ideas from public projects including [UI Craft](https://github.com/educlopez/ui-craft), [Tasteful UI](https://github.com/DonkeyKing01/tasteful-ui-skill), [UI/UX Agent Skill System](https://github.com/sergekostenchuk/ui-ux-agent-skill-system), [UX Discovery Interviewer](https://github.com/JacobLinCool/ux-discovery-interviewer-skill), [UX/UI Principles](https://github.com/uxuiprinciples/agent-skills), and the [Kimi UI/UX skills overview](https://www.kimi.ai/resources/ui-ux-design-skills-for-agents). No upstream code, paid datasets or proprietary reference packs are bundled. See `DESIGN_REFERENCES.md` and `ATTRIBUTION.md`.

## Optional UI UX Pro Max integration

Upstream repository: https://github.com/nextlevelbuilder/ui-ux-pro-max-skill

The upstream project documents a searchable design intelligence engine and a CLI installer. Install separately only if you want to use its current dataset and search scripts:

```bash
npm install -g ui-ux-pro-max-cli
cd /path/to/your/project
uipro init --ai codex
```

Choose the platform that matches your coding agent; the upstream README lists supported agents and a universal option. For ChatGPT Projects, this integration is optional and not automatically installed.

From the Product Prototype OS folder, the adapter can locate an installed upstream search script:

```bash
python3 scripts/run_uiux_search.py \
  --query "banking operations dashboard maker checker" \
  --mode design-system \
  --project "Branch Operations" \
  --root /path/to/your/project

python3 scripts/run_uiux_search.py \
  --query "inline validation error summary focus" \
  --mode ux --root /path/to/your/project

python3 scripts/run_uiux_search.py \
  --query "responsive data table compact filters" \
  --mode stack --root /path/to/your/project
```

The adapter never uses upstream `--force`. If no upstream search script is found, it returns `NOT AVAILABLE`; use the local design standards instead. Check the installed upstream version's help output because its flags and datasets may change. Read `references/ui-ux-pro-max-integration.md` and `ATTRIBUTION.md` before integrating or redistributing upstream files.

## Start prompts

## New workflow commands in v1.3.1

- `/grill-me` Clarify this idea through a few rounds of dependency-ordered questions. Challenge assumptions; do not plan or code until the key decisions are clear.
- `/wayfinder` Create a multi-session decision map. Resolve decisions and dependencies first; do not implement inside decision tickets.
- `/research` Answer these bounded questions from primary sources, cite every material claim, write a dated report and stop when the agreed questions are answered.
- `/experiment` Build the smallest disposable HTML experiment to settle this specific UI/logic question. Use synthetic data and record the decision.
- `/prototype` Build or extend the durable, versioned stakeholder walkthrough. Preserve approved features, themes, tests and documentation.
- `/to-questionnaire` Turn unresolved stakeholder-owned questions into a concise questionnaire for one named recipient.
- `/handoff` Prepare a portable handoff for another session/person/repository. Link canonical files and redact secrets.
- `/teach` Create a separate, cited learning workspace to build this capability over multiple sessions.
- `/wait-what` Re-explain the missing concept/premise in plain English using the project glossary.
- `/writing-for-agents` Review this skill/spec/ticket for clear triggers, progressive disclosure, no-op lines and preserved behavior.

See `workflows/`, `references/agent-workflow-routing.md` and `references/aihero-pattern-assessment.md`.

- `/viability Assess this opportunity. Interview me about the problem, buyer, current workaround, evidence, market alternatives, pricing, unit economics and risks. Do not build yet.`
- `/customer-discovery Create a customer discovery plan for these target segments. Ask about recent actual behavior, current workarounds, spend, budget and procurement; do not invent findings.`
- `/competitors Research direct competitors, substitutes, internal build and doing nothing. Record dated sources and distinguish verified prices from estimates.`
- `/market-size Build bottom-up TAM/SAM/SOM with explicit account counts, units, geography, price assumptions and delivery-capacity constraints.`
- `/pricing Develop value metrics, packaging hypotheses and a pricing experiment. Do not invent market price benchmarks.`
- `/unit-economics Calculate contribution, gross margin, CAC payback, simple LTV proxy and break-even. Show assumptions and low/base/high scenarios.`
- `/roi Build a customer-specific ROI model using cash savings and contribution profit. Exclude gross revenue and unmonetized capacity.`
- `/prioritize Rank discretionary MVP features. Protect mandatory legal, regulatory, security, safety, audit and core controls.`

- `/start I have a vague product idea. Interview me, challenge the problem, research the market, assess viability and stop at the plan gate.`
- `/import Review this existing HTML/repository. Inventory roles, features, workflows, UI states, design tokens and tests. Establish a protected baseline before proposing changes.`
- `/design Generate a product-aware design system for this project. Preserve Light, Black & White and Dark themes. Create master tokens, component contracts, preview and page overrides.`
- `/improve Add this functionality. Identify impacted and unaffected feature IDs, preserve existing behavior, propose a plan, then implement after approval. Update design, docs and tests.`
- `/shape Create the wireframe, screen inventory, hierarchy and state matrix before coding.`
- `/craft Implement an approved surface from the design brief and composition spec.`
- `/redesign Audit the current screen, identify what must be preserved and propose a safe redesign.`
- `/critique Review UX and visual quality without editing source.`
- `/unhappy Design and test loading, empty, error, partial, conflict, offline and domain-specific states.`
- `/polish Refine typography, spacing, copy, iconography and data formatting without changing scope.`
- `/finalize Run the design, accessibility, feature and visual release gates.`
- `/audit Critique this product from business, commercial, domain, UX, design, QA and delivery perspectives. Distinguish evidence, inference and unknowns.`
- `/release Execute protected and new checks, generate handover and release notes, and identify unresolved gates. Do not publish without approval.`

## Included

- Master `SKILL.md`, 19 specialist responsibility contracts, operating model, output contract, quality gates and domain packs.
- v1.3.1 discovery/agent workflow modules, wayfinding and handoff templates, cited research protocol, questionnaire workflow, learning workspace templates and agent-document review checklist.
- Domain packs: BFSI, private equity, hedge funds, Vision AI and general/cross-domain.
- Commercial intelligence module with problem brief, discovery plan, interview guide, competitor matrix, evidence register, assumptions log, market sizing, pricing analysis, pricing experiments, business case and commercial review checklist.
- Dependency-free unit-economics and customer-ROI calculators, low/base/high scenario runner, evidence-gated viability assessment, RICE-style discretionary backlog prioritizer and commercial document generator.
- Project-level `starter/commercial/` workspace with editable project register, templates, examples and copied calculators/document generator.
- Design intelligence integration guide, design-engineering workflow, progressive UX discovery, critique rubric, anti-pattern catalogue, task-plan governance, review checklist and third-party attribution.
- Commercial method, domain commercial lenses, customer discovery, evidence, pricing, market sizing, ROI and viability templates.
- Starter project with five audience walkthrough modes, maker-checker workflow, enterprise design lab and static design-system preview.
- Three themes, machine-readable design tokens, generated CSS, component contracts and page-specific design overrides.
- Sample BRD, PRD, SRS, workflows, business rules, project plan, test plan, manual cases, RTM, backlog, decisions, risk register and handover docs.
- Python structural checker, document generator, token generator/validator, optional upstream-search adapter, static UI hygiene scanner, Playwright tests, in-memory DOM suite and mutation checks.
- GitHub Actions examples for validation and manually triggered GitHub Pages deployment.
- Optional brand guidelines, SVG icon, HTML slide/pitch deck and marketing-asset briefs when requested; these are not prerequisites for application prototypes.

## v1.3.1 workflow validation

Run the package structure and workflow-contract checks:

```bash
python3 scripts/validate_skill_package.py
python3 -m unittest discover -s tests -v
```

The workflow evaluations in `evals/aihero-workflow-evals.md` are behavioral scenarios. A written evaluation case is not an executed model evaluation; record runtime, model, evidence and result when you run them.

## Commercial intelligence tools

Run from the extracted skill root (Python 3.10+; standard library only):

```bash
python3 commercial/scripts/commercial_model.py unit-economics commercial/examples/unit-economics.json
python3 commercial/scripts/commercial_model.py roi commercial/examples/customer-roi.json
python3 commercial/scripts/scenario_analysis.py commercial/examples/unit-economics-scenarios.json
python3 commercial/scripts/viability_assessment.py commercial/examples/viability-assessment.json
python3 commercial/scripts/generate_commercial_docs.py commercial/templates/commercial-project.json --out-dir commercial/generated
python3 commercial/scripts/prioritize_backlog.py commercial/templates/mvp-backlog.csv --output /tmp/mvp-ranked.csv
python3 -m unittest discover -s commercial/tests -v
```

Replace all example values and placeholder evidence IDs before using outputs for decisions. Add `--evidence-register commercial/evidence-register.csv` to cross-check evidence IDs in the viability assessment. The cross-check verifies IDs exist; it does not independently verify source truth or evidence quality.

Read `commercial/README.md`, `commercial/references/commercial-method.md` and `commercial/references/domain-commercial-lenses.md` before commercial assessments.

## Design engineering tools

Run the static UI hygiene scan (stdlib only):

```bash
cd starter
python3 scripts/ui_quality_check.py site --json
python3 tests/test_ui_quality_check.py
```

The score is a deterministic source-pattern check only. It is not a usability score, full accessibility audit or WCAG certification. Use `references/design-critique-rubric.md` for reviewer-led UX evaluation.

The design workbench preview is `starter/site/design-workbench.html`. It demonstrates the three themes, task-surface selection, filtering, record selection and design knobs. Density and motion settings affect the preview; craft level updates the design guidance. These controls do not regenerate a full product prototype automatically.

## Run the starter

From the extracted `product-prototype-os` folder:

```bash
python3 starter/scripts/generate_design_tokens.py
python3 starter/scripts/validate_design_tokens.py
python3 -m http.server 8000 --directory starter/site
```

Open `http://localhost:8000/`.

Build Tailwind locally from the `starter/` directory:

```bash
cd starter
npm install
npm run build
```

Run the starter tests from `starter/` after installing the dev requirements and Chromium:

```bash
python3 -m pip install -r requirements-dev.txt
python3 -m playwright install chromium
python3 tests/test_design_tokens.py
python3 tests/test_workflow.py
python3 tests/test_design.py
python3 tests/test_hub.py
python3 tests/test_design_workbench.py
python3 tests/test_design_workbench_in_memory.py
python3 tests/test_ui_quality_check.py
```

For an offline DOM-only check:

```bash
python3 tests/test_in_memory.py
python3 tests/test_design_workbench_in_memory.py
python3 tests/test_ui_quality_check.py
```

An in-memory test does not prove HTTP navigation, browser storage persistence, assets served correctly or deployment. The HTTP browser tests and GitHub Pages smoke test remain separate release evidence.

## Existing projects

For a new project, copy the contents of `starter/` into a new repository, then replace sample project data and UI with approved requirements. Keep the scripts needed by your project. Do not replace an existing project with starter code.

For an imported application:

1. Inspect the repository, routes/screens, current UI, features, workflows, design tokens, tests and Git status.
2. Record the approved feature baseline from a prior Git commit or immutable snapshot.
3. Create or reconcile `design-system/MASTER.md`, `tokens.json`, `tokens.css`, component contracts and page overrides.
4. Change one area at a time; migrate hard-coded styles in small batches.
5. Run protected tests plus new functional, theme, responsive, accessibility and visual checks.
6. Regenerate derived documentation from the canonical project register.

Do not silently advance the baseline or weaken tests. Explicit approval is required for removing features, changing business rules, permissions, financial calculations, global design tokens or required themes.

## GitHub Pages

The starter includes `pages.yml` for a manually triggered deployment and `validate.yml` for push/PR validation. Configure repository Settings → Pages → Source: GitHub Actions. Review workflow permissions and project paths before enabling deployment.

The deployment workflow compiles Tailwind, validates design tokens, runs browser tests and publishes only the `site/` folder. Do not publish private specifications, customer data, credentials or sensitive sample records. Use synthetic data. A successful CI run does not replace client UAT, security review or production readiness.

## Limits

This is a complete skill package and starter toolkit, not an autonomous production delivery platform. It cannot guarantee correct financial logic, regulatory compliance, zero regression, human usability or real AI detection accuracy. Domain packs are discovery/verification guides, not complete regulatory databases. UI UX Pro Max remains an optional external dependency; its dataset counts and commands may change. Full accessibility certification, real client acceptance, HTTP browser testing and GitHub Pages deployment must be verified in the target environment.
