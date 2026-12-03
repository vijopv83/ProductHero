# ProductHero

**Turn a business idea or an existing application into a researched, designed, tested and documented product prototype.**

ProductHero is a reusable AI product-development skill for product owners, product managers, business analysts, designers, developers, QA teams and founders. It guides ChatGPT, Codex and compatible coding agents through product decisions and delivery without replacing stakeholder approval.

## Capabilities

| Capability | What ProductHero helps you do |
| --- | --- |
| Product discovery | Clarify requirements, challenge assumptions, identify users, map decisions and resolve ambiguity. |
| Research | Investigate markets, competitors, regulations and technical options using dated, cited evidence. |
| Commercial intelligence | Assess customer demand, viability, market size, pricing, unit economics, ROI and MVP priorities. |
| Requirements | Produce BRD, PRD, SRS, business rules, user stories, acceptance criteria, role matrices and field dictionaries. |
| Project planning | Define scope, dependencies, milestones, risks, decisions and approval gates. |
| UX and design | Develop product-specific design systems, wireframes, screen inventories, interaction states and reusable components. |
| Native design studio | Website composition, application/component design, design directions, UX critique, technical audit, hardening, responsive refinement and local static checks; no external skill required. |
| Interactive prototyping | Build static HTML5, locally compiled Tailwind CSS and vanilla JavaScript walkthroughs with synthetic data and simulated roles. |
| Existing product improvement | Inspect existing HTML or repositories, protect approved functionality and implement scoped changes. |
| Quality assurance | Generate test plans, test cases, requirements traceability matrices (RTM), role-based scenarios and regression checks. |
| Stakeholder walkthroughs | Present workflows for clients, developers, testers, trainers and managers. |
| Delivery and handover | Prepare release evidence, documentation, handoffs and approval-controlled deployment plans. |
| Learning and coaching | Explain product and project management decisions, create learning plans and challenge weak assumptions. |

### Domain coverage

- Banking, financial services and insurance (BFSI)
- Private equity and venture capital
- Hedge funds
- Vision AI
- General and cross-domain products

Domain packs guide discovery and verification; they are not substitutes for authoritative regulations or expert review.

### Prototype standards

- HTML5, locally compiled Tailwind CSS and vanilla JavaScript by default.
- Light, Black & White and Dark themes with functional parity.
- Responsive layouts, reusable components and accessible interaction states.
- Synthetic, resettable scenarios and role-based workflow simulation.
- Stable requirement, feature and test IDs; protected baselines and regression checks.
- No backend, production data, new framework or public deployment without approval.

## How to use

### In ChatGPT

1. Create a ChatGPT Project for your product.
2. Add [SKILL.md](SKILL.md), the relevant [references](references/), [workflows](workflows/) and [domain packs](domains/) as project context, or make them available through an accessible GitHub repository.
3. Upload your existing HTML, specifications or other authorized project files if applicable.
4. Use the following project instruction:

> Follow ProductHero's SKILL.md and read the relevant references before acting. Inspect the existing project, clarify requirements, distinguish evidence from assumptions, protect approved functionality and obtain approval for material changes. Use static HTML and Tailwind CSS for prototypes by default. Report actual validation results and unresolved gaps.

ProductHero is a portable instruction and reference package; connecting GitHub does not automatically install or activate it as a native ChatGPT skill.

### In Codex or a compatible coding agent

Clone the skill repository locally:

```bash
git clone https://github.com/vijopv83/ProductHero.git
cd ProductHero
```

Use ProductHero as a standalone skill. For Codex, clone the entire skill folder into `~/.agents/skills/producthero` (or `<project>/.agents/skills/producthero` for project scope); retain its references, scripts and starter. Invoke `$producthero` or ask in natural language. Remove or disable the previous `product-prototype-os` installation to avoid duplicate routing. No external skills, submodules, hooks or design-engine installations. Keep the target project's AGENTS.md, requirements, decisions, tests and design master in its own repository. Ordinary language/runtime/build/browser prerequisites still apply when executing those checks.

For a new static prototype, use [starter/](starter/) as the starting scaffold. For an existing application, inspect and protect its baseline rather than replacing it with starter code.

## Choose a workflow

Use the following as prompt prefixes. They are conversational aliases, not automatically registered slash commands.

| Goal | Prompt aliases |
| --- | --- |
| Clarify a new idea | `/start`, `/grill-me` |
| Plan a complex project | `/wayfinder`, `/plan`, `/status` |
| Investigate external facts | `/research`, `/competitors` |
| Gather stakeholder input | `/customer-discovery`, `/to-questionnaire` |
| Assess commercial viability | `/viability`, `/market-size`, `/pricing`, `/unit-economics`, `/roi`, `/prioritize` |
| Import an existing application | `/import` |
| Design screens and components | `/design`, `/shape`, `/redesign`, `/critique`, `/unhappy`, `/polish` |
| Public-facing websites and landing pages | `/website` |
| Design directions and local alternatives | `/design-directions`, `/variants` |
| Technical UX audit and hardening | `/ui-audit`, `/harden` |
| Targeted refinements | `/clarify`, `/layout`, `/distill`, `/typeset`, `/adapt`, `/optimize`, `/onboard`, `/polish` |
| Test an uncertain design or rule | `/experiment` |
| Build a durable prototype | `/prototype`, `/craft`, `/build` |
| Improve an existing product | `/improve` |
| Validate and demonstrate | `/simulate`, `/test`, `/audit`, `/walkthrough`, `/finalize` |
| Transfer work or prepare release | `/handoff`, `/release` |
| Learn or improve instructions | `/teach`, `/wait-what`, `/writing-for-agents` |

### Example: start with an idea

> /start I want to build a compliance management application for financial institutions. Clarify the problem, target users, workflows, regulatory considerations and commercial viability. Stop at the plan approval gate.

### Example: improve an existing prototype

> /import Inspect my existing HTML application. Inventory its screens, roles, workflows, business rules and tests. Establish a protected feature baseline. Recommend improvements without modifying the source.

### Example: develop an approved workflow

> /prototype Implement the approved workflow using HTML5, Tailwind CSS and vanilla JavaScript. Preserve existing functionality, support all three themes, simulate roles using synthetic data, update requirements and tests, and report validation results.

## Working method

**Discover → Research → Define → Design → Prototype → Validate → Handover**

Use only the stages needed for the current task. Material changes require a clear plan and approval. Keep reusable skill instructions separate from private product data, source code and client specifications.

## Reference material

Start with [SKILL.md](SKILL.md). Explore [workflow guides](workflows/), [specialist and design references](references/), [commercial intelligence](commercial/README.md), [templates](templates/) and the [prototype starter](starter/).

ProductHero provides methods, templates, calculators and testing tools. Its simulations do not establish production security, regulatory compliance, actual customer demand or release readiness. Validate these independently. See [attribution](ATTRIBUTION.md) for external references and the [license](LICENSE) for repository licensing.



Native design: [design studio](references/native-design.md), [design directions](references/design-directions-catalog.md). Run `python3 scripts/design_scan.py /path/to/site --json` for local static evidence. Static checks are not a substitute for browser regression or accessibility testing.
