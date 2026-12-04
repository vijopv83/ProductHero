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

[BFSI](domains/bfsi.md), [private equity](domains/private-equity.md), [hedge funds](domains/hedge-funds.md), [Vision AI](domains/vision-ai.md), [general](domains/general.md). Confirm jurisdiction and actual policy. Design modes Persuade (website), Operate (workflow), Read (information), Experience (demo). Reuse approved tokens; [native design](references/native-design.md), [directions](references/design-directions-catalog.md) on demand.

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
