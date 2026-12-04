# ProductHero

**One standalone AI skill for turning business ideas and existing applications into researched, commercially evaluated, designed, tested and documented products.**

ProductHero helps product owners, product managers, business analysts, designers, developers, QA teams and founders. It covers the whole product lifecycle, but selects only the workflows needed for the current task. It is AI-agnostic: the same instructions, references, templates and local scripts can be used in compatible coding agents and ChatGPT Projects.

**One skill. No external skills, Git submodules, design engines, automatic hooks or third-party asset catalogues to install.**

## What ProductHero can do

| Capability | Typical outputs |
|---|---|
| Product discovery | Problem definition, user personas, decision questions, scope and non-goals |
| Market and competitor research | Dated evidence, market comparisons, opportunities and unresolved questions |
| Commercial intelligence | Customer discovery, viability, TAM/SAM/SOM, pricing, unit economics, ROI, MVP prioritization |
| Requirements | BRD, PRD, SRS, business rules, workflow/state maps, role matrix, field dictionary and acceptance criteria |
| Project management | Decision map, roadmap, dependencies, milestones, risks, change plans and approval gates |
| Native design studio | Website and application design, wireframes, design directions, reusable components, tokens and state coverage |
| UX improvement | Heuristic critique, technical UI audit, accessibility, responsive behavior, hardening, copy and performance |
| Prototyping | Interactive static HTML, Tailwind CSS and vanilla JavaScript with synthetic data, simulated roles and resettable scenarios |
| Existing application changes | Baseline protection, scoped implementation, change impact and regression evidence |
| Engineering discipline | Explicit assumptions, minimal scoped diffs, test-first behavior, debugging, two-pass review and fresh verification |
| Quality engineering | Manual and executable test cases, traceability, role/negative/boundary tests, visual review and release gates |
| Walkthroughs and handoff | Audience-specific demonstrations, UAT scenarios, developer/tester handoff and release evidence |
| Learning | Cited learning paths, practice exercises, decision coaching and plain-language explanations |

Domain packs cover [BFSI](domains/bfsi.md), [private equity](domains/private-equity.md), [hedge funds](domains/hedge-funds.md), [Vision AI](domains/vision-ai.md) and [general products](domains/general.md). They guide discovery and testing; they do not replace current authoritative requirements or domain-expert approval.

## Start here

- [Install and activate](#1-install-and-activate)
- [Your first request](#2-your-first-request)
- [Choose the right workflow](#3-choose-the-right-workflow)
- [Practical usage examples](#4-practical-usage-examples)
- [Native design studio](#5-native-design-studio)
- [Manage project files and deliverables](#6-manage-project-files-and-deliverables)
- [Run checks and interpret results](#7-run-checks-and-interpret-results)
- [Continue work and troubleshoot](#8-continue-work-and-troubleshoot)

## 1. Install and activate

### Codex — personal installation (recommended)

Install once to make ProductHero discoverable across your Codex workspaces. Run in a terminal:

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/vijopv83/ProductHero.git ~/.agents/skills/producthero
```

The standalone v1.4.1 candidate is currently in the [draft pull request](https://github.com/vijopv83/ProductHero/pull/3). Until it is merged, use this command **instead** if you specifically want to evaluate that candidate:

```bash
git clone --branch feature/taste-skill-integration \
  https://github.com/vijopv83/ProductHero.git \
  ~/.agents/skills/producthero
```

The commands assume the destination does not exist. If it already exists, inspect its Git status and branch before updating; do not delete local changes or unrelated skills. The default branch may contain an earlier version. Check `VERSION` and confirm that `SKILL.md` declares `name: producthero` for v1.4.1.

Open your **actual product repository** in Codex, not the ProductHero skill repository. Start a new session if the skill is not discovered. In the Codex prompt, enter:

```text
$producthero

Inspect this project's current state. Tell me which workflow to use
and what evidence or decisions are missing. Do not modify files yet.
```

In Codex interfaces with a skill picker, use it to select ProductHero. The dollar-prefixed invocation is an agent prompt, not a shell command. The remaining slash-prefixed workflow aliases are natural-language instructions within ProductHero, not separately registered Codex commands.

### Codex — project-scoped installation

Use this option when a team wants the skill version scoped to one repository:

```bash
# Run from the product repository root; destination must not exist.
mkdir -p .agents/skills
git clone https://github.com/vijopv83/ProductHero.git .agents/skills/producthero
```

For the v1.4.1 draft, add `--branch feature/taste-skill-integration` to the clone command. If distributing the skill inside a team repository, agree on how to pin and track its files; a nested Git clone is not automatically a committed copy of those files. Keep one active copy of ProductHero per scope and avoid ambiguous versions. Do not overwrite the product repository's own `AGENTS.md`.

### ChatGPT Projects

1. Create a Project for the product you are working on.
2. Add [SKILL.md](SKILL.md) as a source, plus relevant [references](references/), [workflows](workflows/), [domain packs](domains/), and commercial guides/templates as needed. Upload individual files or use an authorized connected repository; don't assume a ZIP will automatically be extracted or its contents loaded.
3. Add your current HTML/source, approved specifications, screenshots and relevant test evidence, subject to confidentiality and tool permissions.
4. Set the following Project instructions:

```text
Use ProductHero's SKILL.md as the operating instructions.
Load only the relevant supporting files for each request.
Inspect the existing product and approved baseline before changing it.
Separate facts, observations, assumptions and unknowns.
Use ProductHero's native design and quality workflows.
Do not install or invoke external skills.
Ask for explicit approval for material changes and public release.
Report actual evidence, unresolved gaps and the next action.
```

Then write a normal request, for example: “Use ProductHero /critique to review my loan approval workflow. Do not edit the application.”

A ChatGPT Project is a context-based way to use the package, not an automatic installation of a native Codex skill. Execution, file edits, browser tests and repository operations depend on the tools and permissions available in that session. If the agent cannot access a referenced file, provide that file rather than letting it infer the contents.

### Other coding agents

Make the complete skill folder available using the host's supported skills mechanism, or instruct the agent to read `SKILL.md` and its relevant references from the repository. No other design skill is needed. Keep the host's own setup, permissions and tools separate from ProductHero's instructions.

### Prerequisites

Reading and using the skill's instructions requires only a compatible agent with access to its files. Git is needed for the clone examples. Python 3.10+ is needed for local calculators, static scanning and package checks. The included prototype starter uses Node/npm for local Tailwind compilation and Python Playwright with Chromium for its browser-related tests. Do not install runtime tools, grant additional access or deploy automatically without approval. Existing projects retain their approved technology stack.

## 2. Your first request

Give ProductHero the task and boundaries rather than restating its entire instruction set. The following prompt is a reusable starting point:

```text
Use ProductHero.

Product / project: [name and purpose]
Current state: [idea / existing prototype / existing application / release]
Target users: [roles and institutions]
Goal: [business outcome and current task]
Inputs: [repository, files, screenshots, requirements, research]
Constraints: [scope, domain, stack, brand, privacy, deadline]
Protect: [approved functionality, business rules, permissions, tests]
Mode: [read-only assessment / planning / approved implementation]
Expected output: [recommendation, plan, prototype, tests or documentation]

Choose the relevant ProductHero workflow. Reuse known information.
Identify missing decisions and evidence. Do not invent facts.
```

Use `$producthero` at the start in Codex if explicit invocation is needed. In ChatGPT and other hosts, say “Use ProductHero.” You do not need to choose every workflow yourself.

### Pick your starting point

| Situation | Start with | Expected first result |
|---|---|---|
| I have an idea, not a specification | `/start` or `/grill-me` | Clarified problem, users and decisions |
| I need to know whether to invest | `/viability` | Evidence gaps, commercial gates and next experiment |
| I have a large, uncertain project | `/wayfinder` | Decision map, dependencies and unresolved questions |
| I have an existing HTML application or repository | `/import` | Current-state inventory and protected baseline proposal |
| I need better UX without changing behavior | `/critique` | Read-only findings and prioritized improvement opportunities |
| I have approved requirements | `/plan` or `/prototype` | Scoped plan or durable implementation within approved scope |
| Something is broken | `/improve` | Reproduction, diagnosis, impact and scoped fix proposal |
| I need to test a candidate | `/test` | Test execution, results and coverage gaps |
| I need release readiness | `/finalize` | Evidence-backed release gate assessment |

ProductHero does not force every request through the full lifecycle. Approval is required for material changes, protected baseline changes and release; read-only review does not authorize a fix.

## 3. Choose the right workflow

The normal lifecycle is discovery → research and validation → decisions → requirements and design → implementation → verification → handoff/release. Iterate where evidence warrants it.

### Discovery, research and strategy

| Prompt alias | What to ask for / what you get |
|---|---|
| `/start`, `/discover`, `/grill-me` | Clarify goals, user needs, conflicts, assumptions and decisions in small rounds. |
| `/wayfinder` | Map a multi-session destination, decisions, dependencies, unknowns and decision tickets; no implementation. |
| `/plan` | Propose scope, non-goals, milestones, dependencies, risks, acceptance criteria and tests. |
| `/status` | Review actual progress, approved decisions, blockers and next action. |
| `/research`, `/competitors` | Bounded research with dated citations, source quality, applicability and a stop condition. |
| `/customer-discovery` | Define target customer, interview plan and evidence needed; no invented interviews. |
| `/to-questionnaire` | Create focused questions for one stakeholder who owns the missing knowledge. |
| `/viability` | Assess problem, demand, feasibility, economics and strategic fit; recommend proceed, validate, pivot or stop. |
| `/market-size` | TAM/SAM/SOM with geography, units, sources, assumptions and sensitivity. |
| `/pricing` | Pricing and packaging hypotheses, evidence and validation experiments. |
| `/unit-economics`, `/roi` | Transparent formulas, costs, returns, assumptions and sensitivity analysis. |
| `/prioritize` | Rank discretionary backlog items without trading away mandatory controls. |

### Design and implementation

| Prompt alias | What to ask for / what you get |
|---|---|
| `/design`, `/shape` | Design brief, user tasks, layout, components, state matrix and acceptance checks. |
| `/website` | Audience, offer, verified proof, page structure, responsive layout and conversion action. |
| `/design-directions`, `/variants` | Up to three materially different directions or disposable local alternatives for selection. |
| `/experiment` | Small disposable experiment answering one uncertainty; record the decision, not a production build. |
| `/import` | Inventory the existing source, roles, flows, dependencies, features, tests and approved baseline. |
| `/prototype`, `/craft`, `/build` | Build an approved durable, interactive stakeholder prototype. |
| `/improve` | Diagnose and implement an approved, limited change without unrelated redesign. |
| `/redesign` | Scope a restyle, layout rework or rebuild; retain protected behavior and evidence. |
| `/critique` | Read-only UX review with severity, user-task impact, evidence and acceptance criteria. |
| `/ui-audit` | Read-only technical UI review: accessibility, responsive, theming, integrity and performance. |
| `/harden`, `/unhappy` | Handle errors, empty/loading states, duplicates, stale state, offline, permissions and recovery. |
| `/clarify`, `/distill`, `/quieter` | Improve copy or remove visual noise without deleting required content or controls. |
| `/layout`, `/typeset`, `/colorize`, `/bolder` | Refine hierarchy, spacing, type and color within approved design tokens. |
| `/adapt`, `/optimize`, `/onboard` | Improve device behavior, measured performance and first-use/empty-state guidance. |
| `/polish`, `/animate`, `/delight` | Refine details and purposeful feedback; respect reduced motion and task context. |
| `/document-design`, `/extract` | Document design decisions, tokens and reusable components; reconcile existing records. |

Native design aliases are described in [the native design studio](references/native-design.md). For implementation-oriented commands, inspect first and obtain scope approval where required.

### Testing, delivery and learning

| Prompt alias | What to ask for / what you get |
|---|---|
| `/simulate` | Synthetic persona and role-based task scenarios; distinguish simulation from real user research. |
| `/debug` | Reproduce, classify failures and test root-cause hypotheses. |
| `/tdd` | Observe valid Red, implement minimal Green and rerun regression. |
| `/code-review` | Read-only specification compliance and engineering quality review. |
| `/verify` | Fresh checks of exact candidate; report evidence and blockers. |
| `/test` | Relevant prior/new, positive, negative, role, boundary, theme and browser tests with actual results. |
| `/audit` | Evaluate product requirements, business controls, traceability and release evidence. |
| `/walkthrough` | Client, developer, tester, trainer or manager demonstration with scenarios and reset. |
| `/finalize`, `/release` | Readiness review, outstanding gates, release plan and explicit approval before publication. |
| `/handoff` | Transfer to another person/session/repository with evidence, canonical links and exact next action. |
| `/teach` | Structured learning mission, cited lessons, practice and learning records. |
| `/wait-what` | Explain a missing premise in plain language; explicitly user-invoked. |
| `/writing-for-agents` | Review or author agent instructions, specs and handoffs for clear, testable behavior. |

These aliases are reusable prompt prefixes, not executable shell commands. If your host rejects a slash command, write “Use ProductHero's test workflow” or equivalent natural language.

## 4. Practical usage examples

All examples are hypothetical instructions, not evidence of completed work. Run only the steps appropriate to the task, and review the preceding output before moving to the next step.

### A. Build a new product from an idea

```text
Use ProductHero /grill-me.
I want to build an internal audit application for financial institutions.
Clarify users, the business problem, operating workflow, compliance
applicability, evidence, roles, permissions and success metrics.
Ask only material decision questions. Do not build yet.
```

After discovery:

```text
Use ProductHero /research and /viability.
Evaluate the confirmed target market, competitors, buyer needs,
commercial assumptions, relevant dated primary sources and risks.
Keep unverified regulatory and market claims explicit.
Recommend proceed, validate, pivot or stop with evidence.
```

Once the business decisions are approved:

```text
Use ProductHero /plan.
Prepare the proposed scope, non-goals, BRD, PRD, SRS, business rules,
workflow states, roles, field dictionary, design brief, acceptance
criteria, test plan and traceability. Identify decisions needing approval.
Do not start implementation before scope approval.
```

Then use `/prototype` with the approved scope, followed by `/test`, `/walkthrough` and `/finalize`.

### B. Import and improve an existing application

```text
Use ProductHero /import.
Inspect this repository and its actual application behavior.
Inventory navigation, screens, roles, permissions, workflows,
calculations, storage, integrations, requirements and tests.
Identify the last approved baseline and proposed protected feature IDs.
Separate observed behavior from proposed requirements.
Do not edit source, tests or baseline.
```

Review the inventory and approve the protected baseline before asking:

```text
Use ProductHero /improve.
Implement the approved change [requirement / change ID and scope].
Identify impacted and unaffected features, data contracts, controls
and tests. Preserve existing business logic and design system.
Update the relevant specifications and run prior and new regression
tests. Do not weaken tests or publish the application.
```

### C. Design or redesign a website

```text
Use ProductHero /website in Persuade mode.
Target: [website or local page].
Audience: [buyer / visitor]. Primary action: [request demo / purchase].
Use the approved brand, real product information and verified assets.
Inspect the current page, propose a content hierarchy and responsive
design, then stop for design approval. Do not invent testimonials,
customer logos, screenshots, performance claims or pricing.
```

When the visual direction is open, ask for `/design-directions` or `/variants`. Once approved, request implementation and verification of the complete conversion flow; do not treat a visually polished page as evidence of conversion uplift.

### D. Audit a regulated enterprise workflow

```text
Use ProductHero /critique and /ui-audit in Operate mode.
Review the capital-call approval or internal audit workbench.
Assess the primary task, navigation, data density, financial precision,
roles, approval context, accessibility, theme parity and failure states.
Separate usability findings, static findings, confirmed functional
defects and untested assumptions. Prioritize by business impact.
Do not modify the application.
```

After review, approve individual issues for `/harden`, `/clarify`, `/layout` or `/improve`. Test permissions, numeric boundaries, duplicates, stale/concurrent actions, state transitions and error recovery where applicable.

### E. Investigate an uncertain behavior

```text
Use ProductHero /experiment.
Question: Which of two approval interaction patterns prevents accidental
submission more effectively in the proposed workflow?
Build the smallest disposable demonstration using synthetic data.
Define observable criteria and a decision to be made.
Keep it separate from the durable prototype. Do not merge the experiment.
```

An experiment is not a deliverable prototype or proof of real-world usability. Record what the experiment actually shows, what remains unknown and the next approved decision.

### F. Assess business viability

```text
Use ProductHero /viability for [product and customer segment].
Assess the buyer problem, purchasing process, alternatives,
differentiation, pricing hypotheses, cost-to-serve and unit economics.
Create evidence and assumptions registers. Show low/base/high scenarios
with explicit units, sources and exclusions. Do not invent customer
interviews, commitments, revenue or market share.
Return the recommended business decision and validation experiments.
```

Use the [commercial module](commercial/README.md) for the included templates, calculators and example commands. Copy the commercial register into the actual project and replace example numbers with evidenced inputs or explicitly labelled assumptions.

### G. Test and prepare a release

```text
Use ProductHero /test and /finalize.
Compare the candidate with the last approved baseline.
Run applicable protected and new functional tests with synthetic data,
including roles, negative cases, boundaries, themes, responsive behavior
and browser interactions. Report commands, environment and expected
versus actual outcomes. Separate FAILED, BLOCKED, SKIPPED, NOT RUN,
MANUAL and PASSED. Do not change the baseline or release the product
to obtain a green result. List pending UAT and approval gates.
```

For client demonstrations use `/walkthrough`; for a new session or team handover use `/handoff`. Publication is a separate explicitly approved action.

### H. Diagnose and implement a change safely

```text
Use ProductHero /debug and /tdd.
Reproduce the reported issue against the current baseline.
Separate application, harness and environment failures.
State root-cause evidence and approved scope. Write a regression test,
observe the expected failure, implement the smallest fix, then rerun
the test and impacted protected tests. Use /code-review and /verify.
Do not edit unrelated code or claim completion without fresh evidence.
No external skill calls.
```

For material work use [native engineering](references/native-engineering.md), [implementation plan](templates/engineering/implementation-plan.md) and [execution ledger](templates/engineering/execution-ledger.md). Keep trivial edits proportionate. Financial and permission controls remain mandatory.

## 5. Native design studio

ProductHero owns design decisions and quality gates. It does not delegate to external design skills.

| Surface mode | User objective | Typical design |
|---|---|---|
| Persuade | Decide and act | Marketing pages, credible proof, conversion actions |
| Operate | Complete a task accurately | Work queues, financial tables, approvals, monitoring |
| Read | Understand | Documentation, reports, training and readable information |
| Experience | Explore | Interactive demonstrations and product showcases |

Choose the mode per surface and scope (page, application/workflow or component). Use existing brand and tokens first. For a new direction, choose from the [12 native starting directions](references/design-directions-catalog.md) and document task fit. Do not impose marketing hero layouts, imagery or decorative effects on operational applications.

Application prototypes maintain **Light, Black & White (mono) and Dark** functional parity. Consider default, hover, focus, active, disabled, loading, empty, partial, error, conflict, offline, permission-denied, read-only and success states as applicable. Preserve state when switching themes.

ProductHero separates mandatory requirements (business correctness, protected behavior, accessibility, privacy, integrity and controls), contextual design recommendations (hierarchy, typography, density and visual restraint), and optional finish. A design preference cannot override a mandatory control.

Read [native design](references/native-design.md), [design engineering](references/design-engineering.md), [design system governance](references/design-system-governance.md) and [quality gates](references/quality-gates.md) for detailed rules and implementation checks.

## 6. Manage project files and deliverables

The skill repository contains reusable guidance; your product repository contains actual product facts, approved requirements and code. Do not use the skill repository as storage for confidential client files.

For a new static prototype, use [starter/](starter/) selectively after approval. Never copy it over an existing application. Keep project records as the source of truth rather than relying on a long chat history.

| Project location | What belongs there |
|---|---|
| `AGENTS.md`, `GLOSSARY.md` | Project conventions and canonical business terminology |
| `spec/project.json` | Structured requirements, features, business rules, tests and project records for the starter document generator |
| `spec/` | BRD, PRD, SRS, backlog, workflow, traceability, test plan and change records |
| `design-system/` | MASTER.md, editable tokens, components, decisions, preview and justified page overrides |
| `research/`, `decisions/`, `wayfinding/` | Dated evidence, ADRs, decision map and unresolved questions |
| `commercial/` | Commercial register, evidence, assumptions, calculations and business case |
| `site/` | Reviewed synthetic static walkthrough; actual project may have a different source layout |
| `tests/` | Protected and candidate executable tests plus fixtures |
| `experiments/`, `handoffs/`, `learning/` | Disposable learning artifacts, context transfers and learning records |

Keep requirement, rule, feature, screen, workflow, test, decision, change and risk IDs stable. Mark what is proposed and what is approved. A starter example is not an approved client baseline.

### Outputs by audience

| Audience | Expected artifacts when in scope |
|---|---|
| Client | Brief, workflow, interactive demonstration, guided scenarios and UAT |
| Developer | BRD/PRD/SRS, business rules, states, fields, roles, integration contracts, design specification and backlog |
| QA | Test strategy, test cases, fixtures, traceability, executable tests and results |
| Product manager | Scope, roadmap, risks, change impact, decisions and release readiness |
| Leadership | Viability, evidence, pricing, unit economics, customer ROI and investment decision |
| Trainer | Step-by-step walkthrough, explanations and recovery scenarios |

Default formats are Markdown, CSV, Mermaid diagrams, static HTML and Playwright test source. Other file formats require the corresponding tools and verified generation; CSV is not a native XLSX workbook.

For projects using the starter's structured register, generate derived Markdown and CSV after reviewing the source data:

```bash
# From the ProductHero skill root; replace the path with your project.
python3 scripts/generate_docs.py /path/to/project
```

This command writes derived files under the project's `spec/` directory. Review the diff and reconcile prose and diagrams; do not overwrite an unrelated project's specifications. See [the output contract](references/output-contract.md).

## 7. Run checks and interpret results

The skill includes local tools. Commands below run from the ProductHero skill root unless stated otherwise. Execute only on authorized files. **Documentation of a command is not evidence that it passed.**

### Package and commercial checks

```bash
python3 scripts/validate_skill_package.py
python3 -m unittest discover -s tests -v
python3 -m unittest discover -s commercial/tests -v
```

For a quick commercial calculation using the illustrative fixtures:

```bash
python3 commercial/scripts/commercial_model.py unit-economics commercial/examples/unit-economics.json
python3 commercial/scripts/commercial_model.py roi commercial/examples/customer-roi.json
```

### Static design checks and preservation

```bash
python3 scripts/design_scan.py starter/site --json
```

For a real HTML-based project, use the actual site path and a new snapshot file outside that site:

```bash
# Capture before an approved change (create the evidence folder first).
python3 scripts/design_scan.py /path/to/project/site \
  --snapshot /path/to/evidence/before.json

# Compare after the change against the same target.
python3 scripts/design_scan.py /path/to/project/site \
  --baseline /path/to/evidence/before.json --json
```

Snapshot creation does not overwrite an existing snapshot. Review findings and retain evidence separately from public artifacts. The scan compares selected static HTML contracts, such as IDs, named fields, links and event/test attributes. It does not establish dynamic JavaScript behavior, financial correctness, rendered contrast or accessibility conformance.

| Scanner exit code | Meaning |
|---|---|
| 0 | No critical static findings or detected removals; other findings may remain |
| 1 | Critical static finding or selected contract removal |
| 2 | Invalid target, snapshot or scan error |

A zero exit code is not release approval.

### Starter build and functional tests

Only if you want to build/test the included starter, run the following in its folder with approved runtime dependencies. For an actual application, use its own approved build and test commands.

```bash
cd starter
npm install
npm run build
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements-dev.txt
python -m playwright install chromium
cd ..
```

Then from the skill root:

```bash
# Starter checks with in-memory browser/DOM tests; not HTTP/deployment evidence.
python3 scripts/run_checks.py starter --baseline baselines/starter-features.json --in-memory

# Broader starter suite including real-browser navigation tests.
python3 scripts/run_checks.py starter --baseline baselines/starter-features.json
```

On Windows, activate the virtual environment using the platform-appropriate command. These are starter examples, not a generic runner for every application. The real-browser suite needs Chromium and a permitted local environment; in-memory tests also depend on browser tooling. A blocked browser must be reported as blocked, not bypassed by weakening security or substituting a static result.

### Read a validation report

| Status | Meaning |
|---|---|
| PASSED | The named check executed and met its criteria |
| FAILED | The executed check did not meet its criteria |
| BLOCKED | An environment, dependency or permission prevented execution/completion |
| SKIPPED | A check was explicitly excluded, with a reason |
| NOT RUN | No execution evidence |
| MANUAL | Human review or manual verification required; record its outcome separately |

Verify real task completion, not just presence of elements. Review negative and boundary cases, permission controls, accessible keyboard navigation, focus, contrast, zoom, responsive behavior, themes and actual performance as relevant. Keep a static UI score distinct from heuristic UX assessment, functional regression, security review, regulatory applicability and UAT.

Release only after mandatory gates pass and authorized stakeholders approve. The starter includes a manually triggered [GitHub Pages workflow](starter/.github/workflows/pages.yml) that publishes only `site/`. Do not enable or run publication without privacy review, repository setup and explicit approval; never include confidential specifications or customer data in a public demo.

See [VALIDATION.md](VALIDATION.md) for actual candidate status and [quality gates](references/quality-gates.md) for release criteria.

## 8. Continue work and troubleshoot

### Continue the same project

Ask “Use ProductHero /status. Read the current project decisions, baseline and latest test results. Identify the next highest-priority action.” Reuse canonical project files and decisions. Only create a handoff when work actually moves to a different session, person or repository.

Every run should end with four proportionate sections: **Run result**, **What next**, **What follows**, and **Which model to use** (qualified by available model choices). The result must state what changed, what was verified and what remains open. You can decide whether to approve the suggested next action.

### Common questions

| Problem | Action |
|---|---|
| ProductHero does not appear in the skill picker | Check folder path, complete files, the skill name in SKILL.md and checked-out version; start a new agent session. |
| The old skill name is still shown | Check whether an older `product-prototype-os` installation or branch is being loaded; disable only the superseded copy after confirming the new one works. |
| A slash command is unrecognized | Use `$producthero` plus plain-language instructions, e.g. “Use ProductHero's critique workflow.” |
| A reference cannot be read | Make the file available to the agent; do not guess its content. |
| The agent wants to install another skill | Use the native ProductHero workflow. No external skill installation is required. |
| The agent proposes replacing the entire product | Request `/import` and a read-only preservation inventory; approve exact scope before implementation. |
| The agent claims a test passed without evidence | Request the command, environment, assertions, actual result and coverage gaps. Mark unexecuted checks NOT RUN. |
| Browser/build tools are unavailable | Run only authorized available checks and record the missing prerequisites; do not claim browser or build success. |
| Moving to a new product | Use a separate workspace and canonical records; reuse the skill, not confidential data from another product. |

### Update ProductHero

For an existing Git installation, inspect the branch, version and working tree before updating:

```bash
git -C ~/.agents/skills/producthero status --short --branch
git -C ~/.agents/skills/producthero log -1 --oneline
git -C ~/.agents/skills/producthero fetch origin
```

Review the intended revision and [upgrade notes](UPGRADE_NOTES.md), then update only when the existing work is protected. Re-run the package checks. Do not assume a draft branch is a validated release.

## Package reference

| Resource | Purpose |
|---|---|
| [SKILL.md](SKILL.md) | One master skill and task router |
| [workflows/](workflows/) | Discovery, decision mapping, research, experiments, questionnaires, handoff and learning |
| [references/](references/) | Operating model, native design, output contracts and quality gates |
| [domains/](domains/) | Domain-specific discovery and validation guidance |
| [commercial/](commercial/) | Commercial decision framework, templates and calculators |
| [templates/](templates/) | Reusable project and design templates |
| [starter/](starter/) | Example static product walkthrough, design system and tests |
| [scripts/](scripts/), [tests/](tests/) | Local validation, document generation and package tests |
| [evals/](evals/) | Proposed behavioral evaluation scenarios |
| [VALIDATION.md](VALIDATION.md) | Recorded execution status and limitations |

ProductHero supports product decisions and delivery; it does not establish market demand, production security, regulatory compliance, accounting correctness, actual user acceptance or deployment readiness without appropriate evidence. See [ATTRIBUTION.md](ATTRIBUTION.md) for research provenance and [LICENSE](LICENSE) for licensing.
