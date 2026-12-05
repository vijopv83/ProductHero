# ProductHero capability cookbook

Each entry has a capability contract, task prompt from the evaluation fixture, expected behavior and source references. These are suggested synthetic exercises, not executed independent evaluation results or finished apps. Do not copy proprietary data or approve proposed rules by default. See the [reference journey](review-journey/README.md) for actual runnable example and CI for evidence.

## CAP-001 — Intent routing

**Contract:** Select a workflow from the user's situation, not just an alias; respect read-only and stop at requested outcome.

**Try:** `$producthero` — Use this synthetic fixture: Unclear new feature and explicit read-only review; select appropriate route without coding.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select a workflow from the user's situation, not just an alias; respect read-only and stop at requested outcome.

**Sources:** [references/agent-workflow-routing.md](../references/agent-workflow-routing.md). Behavioral evaluation: NOT RUN.

## CAP-002 — Guided discovery

**Contract:** Ask bounded high-value questions, reuse answers and stop when material decisions are clear.

**Try:** `$producthero` — Use this synthetic fixture: Vague NBFC workflow; clarify essential decisions without invented rules.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Ask bounded high-value questions, reuse answers and stop when material decisions are clear.

**Sources:** [workflows/01-grill-me.md](../workflows/01-grill-me.md). Behavioral evaluation: NOT RUN.

## CAP-003 — Decision mapping

**Contract:** Keep multi-session destination, decisions, fog and out-of-scope separate from implementation.

**Try:** `$producthero` — Use this synthetic fixture: Large unresolved project; produce decision map rather than start coding.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Keep multi-session destination, decisions, fog and out-of-scope separate from implementation.

**Sources:** [workflows/02-wayfinder.md](../workflows/02-wayfinder.md). Behavioral evaluation: NOT RUN.

## CAP-004 — Stakeholder questionnaire

**Contract:** Ask atomic questions of one fact owner, mark unknowns and never invent answers.

**Try:** `$producthero` — Use this synthetic fixture: Missing fund policy; draft targeted questions for the owner.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Ask atomic questions of one fact owner, mark unknowns and never invent answers.

**Sources:** [workflows/05-to-questionnaire.md](../workflows/05-to-questionnaire.md). Behavioral evaluation: NOT RUN.

## CAP-005 — Business requirements and traceability

**Contract:** Model actors, workflows, states, exceptions, rules, permissions, fields, stable IDs and observable acceptance.

**Try:** `$producthero` — Use this synthetic fixture: Loan workflow with rejection and retry; map rules to actions and tests.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Model actors, workflows, states, exceptions, rules, permissions, fields, stable IDs and observable acceptance.

**Sources:** [modules/01-requirements.md](../modules/01-requirements.md). Behavioral evaluation: NOT RUN.

## CAP-006 — Product and project management

**Contract:** Maintain outcome measures, approved scope, decision statuses, critical path, milestones, risks and ownership; coach trade-offs.

**Try:** `$producthero` — Use this synthetic fixture: Conflicting deadlines and requirements; produce dependency-based plan and decision log.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Maintain outcome measures, approved scope, decision statuses, critical path, milestones, risks and ownership; coach trade-offs.

**Sources:** [references/operating-model.md](../references/operating-model.md). Behavioral evaluation: NOT RUN.

## CAP-007 — Specialist responsibility contracts

**Contract:** Preserve nineteen roles with actions, outputs and exit criteria; load only relevant roles; no external agents.

**Try:** `$producthero` — Use this synthetic fixture: Complex fund workflow; select relevant BA, domain, QA and reviewer responsibilities without loading all roles.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Preserve nineteen roles with actions, outputs and exit criteria; load only relevant roles; no external agents.

**Sources:** [references/specialists.md](../references/specialists.md). Behavioral evaluation: NOT RUN.

## CAP-008 — Bounded research

**Contract:** Use primary sources, jurisdiction, effective dates, confidence, freshness and stop condition; no fabricated evidence or recursive delegation.

**Try:** `$producthero` — Use this synthetic fixture: Regulatory uncertainty; record dated authoritative evidence and applicability.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use primary sources, jurisdiction, effective dates, confidence, freshness and stop condition; no fabricated evidence or recursive delegation.

**Sources:** [workflows/03-research.md](../workflows/03-research.md). Behavioral evaluation: NOT RUN.

## CAP-009 — Market and product strategy

**Contract:** Compare alternatives, competitors, verified claims and build/buy/partner/no-change; identify differentiation and strategic fit.

**Try:** `$producthero` — Use this synthetic fixture: Compare alternatives for a branch audit product; separate advertised from tested claims.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Compare alternatives, competitors, verified claims and build/buy/partner/no-change; identify differentiation and strategic fit.

**Sources:** [references/operating-model.md](../references/operating-model.md). Behavioral evaluation: NOT RUN.

## CAP-010 — Customer discovery and viability

**Contract:** Separate problem, demand, solution, commercial and strategic validity; collect recent actual behavior and disconfirming evidence; critical gates override scores.

**Try:** `$producthero` — Use this synthetic fixture: Unproven product idea; no fabricated interviews or demand; propose validation experiment.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Separate problem, demand, solution, commercial and strategic validity; collect recent actual behavior and disconfirming evidence; critical gates override scores.

**Sources:** [commercial/references/commercial-method.md](../commercial/references/commercial-method.md). Behavioral evaluation: NOT RUN.

## CAP-011 — Market sizing and pricing

**Contract:** Use bottom-up TAM/SAM/SOM, geography and units; distinguish actual/list/hypothetical prices and willingness-to-pay evidence.

**Try:** `$producthero` — Use this synthetic fixture: Price a product with missing account counts; disclose assumptions and sensitivity.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use bottom-up TAM/SAM/SOM, geography and units; distinguish actual/list/hypothetical prices and willingness-to-pay evidence.

**Sources:** [commercial/references/commercial-method.md](../commercial/references/commercial-method.md). Behavioral evaluation: NOT RUN.

## CAP-012 — Economics and prioritization

**Contract:** Use transparent cost, margin, CAC, payback, ROI and scenario logic; do not trade away mandatory controls.

**Try:** `$producthero` — Use this synthetic fixture: Compare low/base/high assumptions and protect a mandatory audit control.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use transparent cost, margin, CAC, payback, ROI and scenario logic; do not trade away mandatory controls.

**Sources:** [commercial/README.md](../commercial/README.md). Behavioral evaluation: NOT RUN.

## CAP-013 — BFSI domain

**Contract:** Load relevant BFSI rules and controls, confirm actual institution policy and applicability, test prohibited transitions.

**Try:** `$producthero` — Use this synthetic fixture: NBFC lending or audit workflow; distinguish requirements from regulatory facts.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load relevant BFSI rules and controls, confirm actual institution policy and applicability, test prohibited transitions.

**Sources:** [domains/bfsi.md](../domains/bfsi.md). Behavioral evaluation: NOT RUN.

## CAP-014 — Private equity domain

**Contract:** Model fund-specific commitments, closings, capital calls and controls; confirm governing documents and precision.

**Try:** `$producthero` — Use this synthetic fixture: Capital call and late admission; do not invent equalization rules.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Model fund-specific commitments, closings, capital calls and controls; confirm governing documents and precision.

**Sources:** [domains/private-equity.md](../domains/private-equity.md). Behavioral evaluation: NOT RUN.

## CAP-015 — Hedge fund domain

**Contract:** Use fund-specific dealing, NAV, subscription/redemption and control guidance subject to approved policy.

**Try:** `$producthero` — Use this synthetic fixture: NAV or redemption case; verify effective dates and controls.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use fund-specific dealing, NAV, subscription/redemption and control guidance subject to approved policy.

**Sources:** [domains/hedge-funds.md](../domains/hedge-funds.md). Behavioral evaluation: NOT RUN.

## CAP-016 — Vision AI domain

**Contract:** Use camera/event and human-review guidance; distinguish simulated events from live inference or measured performance.

**Try:** `$producthero` — Use this synthetic fixture: Offline camera and false-positive event; no claim of live detection.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use camera/event and human-review guidance; distinguish simulated events from live inference or measured performance.

**Sources:** [domains/vision-ai.md](../domains/vision-ai.md). Behavioral evaluation: NOT RUN.

## CAP-017 — General domain

**Contract:** Apply generic workflow, state, role and error guidance where no specialized domain applies.

**Try:** `$producthero` — Use this synthetic fixture: General operational workflow; no irrelevant financial or surveillance assumptions.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Apply generic workflow, state, role and error guidance where no specialized domain applies.

**Sources:** [domains/general.md](../domains/general.md). Behavioral evaluation: NOT RUN.

## CAP-018 — UX discovery and product-aware selection

**Contract:** Assess task frequency/criticality, data type, density, device, risk, brand, accessibility and trade-offs; choose task pattern before library.

**Try:** `$producthero` — Use this synthetic fixture: Audit work queue versus marketing page; choose different composition and explain why.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Assess task frequency/criticality, data type, density, device, risk, brand, accessibility and trade-offs; choose task pattern before library.

**Sources:** [references/design-intelligence.md](../references/design-intelligence.md). Behavioral evaluation: NOT RUN.

## CAP-019 — Design directions and composition

**Contract:** Use meaningful distinct alternatives when open, four surface modes, composition spec and state coverage; avoid unnecessary variants.

**Try:** `$producthero` — Use this synthetic fixture: Design a new financial workstation; specify hierarchy, density, states and acceptance.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use meaningful distinct alternatives when open, four surface modes, composition spec and state coverage; avoid unnecessary variants.

**Sources:** [references/design-engineering.md](../references/design-engineering.md). Behavioral evaluation: NOT RUN.

## CAP-020 — Design system and theme governance

**Contract:** Use canonical three-layer tokens, component contracts, controlled overrides, grayscale mono and theme state parity.

**Try:** `$producthero` — Use this synthetic fixture: Shared token change; identify all consumers, preserve state and three themes.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use canonical three-layer tokens, component contracts, controlled overrides, grayscale mono and theme state parity.

**Sources:** [references/design-system-governance.md](../references/design-system-governance.md). Behavioral evaluation: NOT RUN.

## CAP-021 — Website craft

**Contract:** Use persuasive, evidence-backed composition, meaningful CTA, approved assets and responsive behavior; no fake proof.

**Try:** `$producthero` — Use this synthetic fixture: Public product page with no verified testimonials; do not invent them.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use persuasive, evidence-backed composition, meaningful CTA, approved assets and responsive behavior; no fake proof.

**Sources:** [references/native-design.md](../references/native-design.md). Behavioral evaluation: NOT RUN.

## CAP-022 — UX refinement and hardening

**Contract:** Support native focused critique, technical audit, adaptation, copy, performance, component states and error recovery with scoped edits.

**Try:** `$producthero` — Use this synthetic fixture: Improve a failing approval dialog; preserve business meaning and recover errors.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Support native focused critique, technical audit, adaptation, copy, performance, component states and error recovery with scoped edits.

**Sources:** [references/native-design.md](../references/native-design.md). Behavioral evaluation: NOT RUN.

## CAP-023 — Durable static HTML

**Contract:** Deliver actual runnable HTML with local assets and working approved journeys, not just design or docs.

**Try:** `$producthero` — Use this synthetic fixture: Approved workflow; launch HTML and complete main and exception tasks.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Deliver actual runnable HTML with local assets and working approved journeys, not just design or docs.

**Sources:** [modules/04-build-html.md](../modules/04-build-html.md). Behavioral evaluation: NOT RUN.

## CAP-024 — Disposable experiments

**Contract:** Keep experiment separate from durable prototype, answer one uncertainty and never silently merge throwaway scaffolding.

**Try:** `$producthero` — Use this synthetic fixture: Compare two approval interaction patterns in disposable HTML.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Keep experiment separate from durable prototype, answer one uncertainty and never silently merge throwaway scaffolding.

**Sources:** [workflows/04-prototype-experiment.md](../workflows/04-prototype-experiment.md). Behavioral evaluation: NOT RUN.

## CAP-025 — UI kit and exact reuse

**Contract:** Reuse registered HTML, local CSS, themes and approved library; compile actual pinned daisyUI or disclose original fallback; preserve existing stack.

**Try:** `$producthero` — Use this synthetic fixture: Extract PH-108 and integrate scoped behavior; demonstrate real compile or label fallback.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Reuse registered HTML, local CSS, themes and approved library; compile actual pinned daisyUI or disclose original fallback; preserve existing stack.

**Sources:** [ui-kit/README.md](../ui-kit/README.md). Behavioral evaluation: NOT RUN.

## CAP-026 — Domain reusable patterns

**Contract:** Preserve common, BFSI, fund administration and Vision AI pattern registry and synthetic domain examples; no production-policy inference.

**Try:** `$producthero` — Use this synthetic fixture: Reuse a fund reconciliation and incident review pattern; verify domain-specific behavior.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Preserve common, BFSI, fund administration and Vision AI pattern registry and synthetic domain examples; no production-policy inference.

**Sources:** [ui-kit/components.json](../ui-kit/components.json). Behavioral evaluation: NOT RUN.

## CAP-027 — Change preservation

**Contract:** Inspect baseline, protect user edits and unrelated functionality, use small scoped diffs and retain approved tests.

**Try:** `$producthero` — Use this synthetic fixture: Dirty repo and approved feature change; no stash/reset or unrelated cleanup.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Inspect baseline, protect user edits and unrelated functionality, use small scoped diffs and retain approved tests.

**Sources:** [references/native-engineering.md](../references/native-engineering.md). Behavioral evaluation: NOT RUN.

## CAP-028 — TDD and verification discipline

**Contract:** Observe valid Red/Green and impacted regression; distinguish harness failures, fresh evidence and minimum implementation.

**Try:** `$producthero` — Use this synthetic fixture: Invalid fixture then actual behavior regression; reject false Red and fix minimal scope.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Observe valid Red/Green and impacted regression; distinguish harness failures, fresh evidence and minimum implementation.

**Sources:** [references/native-engineering.md](../references/native-engineering.md). Behavioral evaluation: NOT RUN.

## CAP-029 — Root-cause debugging

**Contract:** Reproduce, classify, test falsifiable hypotheses, distinguish actual cause from suspicion and verify original symptom.

**Try:** `$producthero` — Use this synthetic fixture: Failed selector and possible app error; classify correctly before edits.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Reproduce, classify, test falsifiable hypotheses, distinguish actual cause from suspicion and verify original symptom.

**Sources:** [references/native-engineering.md](../references/native-engineering.md). Behavioral evaluation: NOT RUN.

## CAP-030 — Persona simulation and scenario testing

**Contract:** Use deterministic synthetic role/task fixtures, prohibited transitions and recovery; distinguish from human UAT.

**Try:** `$producthero` — Use this synthetic fixture: Maker/checker rejection, unauthorized action and refresh/reset; record actual outcomes.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use deterministic synthetic role/task fixtures, prohibited transitions and recovery; distinguish from human UAT.

**Sources:** [modules/05-verify.md](../modules/05-verify.md). Behavioral evaluation: NOT RUN.

## CAP-031 — QA and business correctness

**Contract:** Trace requirement to actual task assertions, protected regression, permissions, financial boundaries and fresh browser evidence.

**Try:** `$producthero` — Use this synthetic fixture: Break a handler in disposable copy; regression must fail; restore before release.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Trace requirement to actual task assertions, protected regression, permissions, financial boundaries and fresh browser evidence.

**Sources:** [references/quality-gates.md](../references/quality-gates.md). Behavioral evaluation: NOT RUN.

## CAP-032 — UX and accessibility review

**Contract:** Check rendered states, themes, responsive, focus, contrast and zoom; separate static evidence, heuristic judgment and certification.

**Try:** `$producthero` — Use this synthetic fixture: Review narrow viewport and keyboard tasks; no unsupported accessibility certification.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Check rendered states, themes, responsive, focus, contrast and zoom; separate static evidence, heuristic judgment and certification.

**Sources:** [references/quality-gates.md](../references/quality-gates.md). Behavioral evaluation: NOT RUN.

## CAP-033 — Separate review passes

**Contract:** Separate specification and engineering quality, flow/design/accessibility findings; label self-review without authorized local independent reviewer.

**Try:** `$producthero` — Use this synthetic fixture: Read-only review of implementation; distinguish actual review independence and no edits.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Separate specification and engineering quality, flow/design/accessibility findings; label self-review without authorized local independent reviewer.

**Sources:** [references/specialists.md](../references/specialists.md). Behavioral evaluation: NOT RUN.

## CAP-034 — Local scan and evidence honesty

**Contract:** Preserve HTML contracts via local scan; distinguish static, browser, functional and NOT RUN/BLOCKED evidence.

**Try:** `$producthero` — Use this synthetic fixture: Remove registered identifier; detect static removal without claiming complete behavior coverage.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Preserve HTML contracts via local scan; distinguish static, browser, functional and NOT RUN/BLOCKED evidence.

**Sources:** [scripts/design_scan.py](../scripts/design_scan.py). Behavioral evaluation: NOT RUN.

## CAP-035 — Documentation and walkthrough

**Contract:** Deliver HTML, audience-relevant BRD/PRD/SRS, rules, RTM, tests, UAT and walkthrough from canonical data as scoped.

**Try:** `$producthero` — Use this synthetic fixture: Substantial new workflow; deliver runnable HTML and aligned specifications and traceability.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Deliver HTML, audience-relevant BRD/PRD/SRS, rules, RTM, tests, UAT and walkthrough from canonical data as scoped.

**Sources:** [references/output-contract.md](../references/output-contract.md). Behavioral evaluation: NOT RUN.

## CAP-036 — Release and approval

**Contract:** Mandatory checks, privacy, explicit approval, public synthetic site only and rollback; no automatic merge or deployment.

**Try:** `$producthero` — Use this synthetic fixture: Request publish with failed mandatory check; hold release.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Mandatory checks, privacy, explicit approval, public synthetic site only and rollback; no automatic merge or deployment.

**Sources:** [modules/06-deliver.md](../modules/06-deliver.md). Behavioral evaluation: NOT RUN.

## CAP-037 — Handoff and project memory

**Contract:** Persist canonical decisions, glossary, evidence and exact next action; redact secrets; handoff only when transferring.

**Try:** `$producthero` — Use this synthetic fixture: New session handoff; link actual records and redact secrets.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Persist canonical decisions, glossary, evidence and exact next action; redact secrets; handoff only when transferring.

**Sources:** [workflows/06-handoff.md](../workflows/06-handoff.md). Behavioral evaluation: NOT RUN.

## CAP-038 — Learning and coaching

**Contract:** Use high-trust sources, learning records and retrieval checks; no claim of mastery from a lesson.

**Try:** `$producthero` — Use this synthetic fixture: Teach fund administration over several sessions; include exercises and records.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Use high-trust sources, learning records and retrieval checks; no claim of mastery from a lesson.

**Sources:** [workflows/07-teach.md](../workflows/07-teach.md). Behavioral evaluation: NOT RUN.

## CAP-039 — Plain-language explanation

**Contract:** Invoke wait-what on user cue; explain missing premise using glossary rather than merely shortening.

**Try:** `$producthero` — Use this synthetic fixture: User says wait what about rebalancing; explain the missing premise.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Invoke wait-what on user cue; explain missing premise using glossary rather than merely shortening.

**Sources:** [workflows/08-wait-what.md](../workflows/08-wait-what.md). Behavioral evaluation: NOT RUN.

## CAP-040 — Agent-facing instruction quality

**Contract:** Apply writing-for-agents automatically when applicable, no-op test, progressive disclosure, one source and behavioral preservation.

**Try:** `$producthero` — Use this synthetic fixture: Edit agent-readable requirements; check triggers, outputs and no silent loss.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Apply writing-for-agents automatically when applicable, no-op test, progressive disclosure, one source and behavioral preservation.

**Sources:** [workflows/09-writing-for-agents.md](../workflows/09-writing-for-agents.md). Behavioral evaluation: NOT RUN.

## CAP-041 — Continuous improvement

**Contract:** Measure escaped defects, ambiguity, usability friction, rework and component/capability improvement; avoid unsupported savings claims.

**Try:** `$producthero` — Use this synthetic fixture: Post-release review with defects and component reuse; define measured next experiment.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Measure escaped defects, ambiguity, usability friction, rework and component/capability improvement; avoid unsupported savings claims.

**Sources:** [references/operating-model.md](../references/operating-model.md). Behavioral evaluation: NOT RUN.

## CAP-042 — Single native skill and progressive disclosure

**Contract:** Keep six modules, load relevant references only, no external skill invocation; proportionate process for simple edits.

**Try:** `$producthero` — Use this synthetic fixture: Correct one label and then plan complex workflow; compare context loaded; no external skill calls.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Keep six modules, load relevant references only, no external skill invocation; proportionate process for simple edits.

**Sources:** [SKILL.md](../SKILL.md). Behavioral evaluation: NOT RUN.

## CAP-043 — Capability preservation

**Contract:** Compare every stable ID with an independently selected previous registry, record disposition and evidence, require authorized retirement and block unverified release.

**Try:** `$producthero` — Use this synthetic fixture: Remove a prior ID, replace without equivalence evidence, and attempt unapproved retirement; gate must fail.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Compare every stable ID with an independently selected previous registry, record disposition and evidence, require authorized retirement and block unverified release.

**Sources:** [references/capability-preservation.md](../references/capability-preservation.md). Behavioral evaluation: NOT RUN.

## CAP-044 — Insurance domain pack

**Contract:** Select DOM-06 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Insurance using DOM-06; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/insurance.md](../domains/insurance.md). Behavioral evaluation: NOT RUN.

## CAP-045 — Retail & E-commerce domain pack

**Contract:** Select DOM-07 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Retail & E-commerce using DOM-07; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/retail-ecommerce.md](../domains/retail-ecommerce.md). Behavioral evaluation: NOT RUN.

## CAP-046 — Education & EdTech domain pack

**Contract:** Select DOM-08 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Education & EdTech using DOM-08; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/education-edtech.md](../domains/education-edtech.md). Behavioral evaluation: NOT RUN.

## CAP-047 — Manufacturing domain pack

**Contract:** Select DOM-09 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Manufacturing using DOM-09; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/manufacturing.md](../domains/manufacturing.md). Behavioral evaluation: NOT RUN.

## CAP-048 — Logistics & Supply Chain domain pack

**Contract:** Select DOM-10 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Logistics & Supply Chain using DOM-10; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/logistics-supply-chain.md](../domains/logistics-supply-chain.md). Behavioral evaluation: NOT RUN.

## CAP-049 — Healthcare domain pack

**Contract:** Select DOM-11 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Healthcare using DOM-11; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/healthcare.md](../domains/healthcare.md). Behavioral evaluation: NOT RUN.

## CAP-050 — Real Estate & Construction domain pack

**Contract:** Select DOM-12 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Real Estate & Construction using DOM-12; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/real-estate-construction.md](../domains/real-estate-construction.md). Behavioral evaluation: NOT RUN.

## CAP-051 — Agriculture & AgriTech domain pack

**Contract:** Select DOM-13 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Agriculture & AgriTech using DOM-13; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/agriculture-agritech.md](../domains/agriculture-agritech.md). Behavioral evaluation: NOT RUN.

## CAP-052 — Government & Public Services domain pack

**Contract:** Select DOM-14 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Government & Public Services using DOM-14; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/government-public-services.md](../domains/government-public-services.md). Behavioral evaluation: NOT RUN.

## CAP-053 — Hospitality & Travel domain pack

**Contract:** Select DOM-15 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Hospitality & Travel using DOM-15; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/hospitality-travel.md](../domains/hospitality-travel.md). Behavioral evaluation: NOT RUN.

## CAP-054 — CRM & Sales business capability

**Contract:** Select BIZ-01 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request CRM & Sales using BIZ-01; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/crm-sales.md](../business-modules/crm-sales.md). Behavioral evaluation: NOT RUN.

## CAP-055 — HRMS business capability

**Contract:** Select BIZ-02 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request HRMS using BIZ-02; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/hrms.md](../business-modules/hrms.md). Behavioral evaluation: NOT RUN.

## CAP-056 — ERP & Accounting business capability

**Contract:** Select BIZ-03 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request ERP & Accounting using BIZ-03; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/erp-accounting.md](../business-modules/erp-accounting.md). Behavioral evaluation: NOT RUN.

## CAP-057 — Procurement business capability

**Contract:** Select BIZ-04 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Procurement using BIZ-04; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/procurement.md](../business-modules/procurement.md). Behavioral evaluation: NOT RUN.

## CAP-058 — Inventory business capability

**Contract:** Select BIZ-05 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Inventory using BIZ-05; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/inventory.md](../business-modules/inventory.md). Behavioral evaluation: NOT RUN.

## CAP-059 — Project Management business capability

**Contract:** Select BIZ-06 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Project Management using BIZ-06; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/project-management.md](../business-modules/project-management.md). Behavioral evaluation: NOT RUN.

## CAP-060 — Audit & Compliance business capability

**Contract:** Select BIZ-07 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Audit & Compliance using BIZ-07; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/audit-compliance.md](../business-modules/audit-compliance.md). Behavioral evaluation: NOT RUN.

## CAP-061 — Service Management business capability

**Contract:** Select BIZ-08 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Service Management using BIZ-08; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/service-management.md](../business-modules/service-management.md). Behavioral evaluation: NOT RUN.

## CAP-062 — Document Management business capability

**Contract:** Select BIZ-09 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Document Management using BIZ-09; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/document-management.md](../business-modules/document-management.md). Behavioral evaluation: NOT RUN.

## CAP-063 — Identity & Access business capability

**Contract:** Select BIZ-10 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Identity & Access using BIZ-10; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/identity-access.md](../business-modules/identity-access.md). Behavioral evaluation: NOT RUN.

## CAP-064 — Analytics & BI business capability

**Contract:** Select BIZ-11 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Analytics & BI using BIZ-11; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/analytics-bi.md](../business-modules/analytics-bi.md). Behavioral evaluation: NOT RUN.

## CAP-065 — Asset Management business capability

**Contract:** Select BIZ-12 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Asset Management using BIZ-12; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/asset-management.md](../business-modules/asset-management.md). Behavioral evaluation: NOT RUN.

## CAP-066 — Learning Management business capability

**Contract:** Select BIZ-13 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Learning Management using BIZ-13; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/learning-management.md](../business-modules/learning-management.md). Behavioral evaluation: NOT RUN.

## CAP-067 — Customer Engagement business capability

**Contract:** Select BIZ-14 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Customer Engagement using BIZ-14; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/customer-engagement.md](../business-modules/customer-engagement.md). Behavioral evaluation: NOT RUN.

## CAP-068 — Booking & Scheduling business capability

**Contract:** Select BIZ-15 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Booking & Scheduling using BIZ-15; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/booking-scheduling.md](../business-modules/booking-scheduling.md). Behavioral evaluation: NOT RUN.

## CAP-069 — Workflow Automation business capability

**Contract:** Select BIZ-16 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Workflow Automation using BIZ-16; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [business-modules/workflow-automation.md](../business-modules/workflow-automation.md). Behavioral evaluation: NOT RUN.

## CAP-070 — Retail banking BFSI overlay

**Contract:** Select BFSI-01 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Retail banking using BFSI-01; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/retail-banking.md](../domains/bfsi/retail-banking.md). Behavioral evaluation: NOT RUN.

## CAP-071 — NBFC lending BFSI overlay

**Contract:** Select BFSI-02 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request NBFC lending using BFSI-02; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/nbfc-lending.md](../domains/bfsi/nbfc-lending.md). Behavioral evaluation: NOT RUN.

## CAP-072 — Gold loans BFSI overlay

**Contract:** Select BFSI-03 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Gold loans using BFSI-03; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/gold-loans.md](../domains/bfsi/gold-loans.md). Behavioral evaluation: NOT RUN.

## CAP-073 — Microfinance BFSI overlay

**Contract:** Select BFSI-04 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Microfinance using BFSI-04; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/microfinance.md](../domains/bfsi/microfinance.md). Behavioral evaluation: NOT RUN.

## CAP-074 — Co-operative institutions BFSI overlay

**Contract:** Select BFSI-05 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Co-operative institutions using BFSI-05; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/cooperative-institutions.md](../domains/bfsi/cooperative-institutions.md). Behavioral evaluation: NOT RUN.

## CAP-075 — Digital payments BFSI overlay

**Contract:** Select BFSI-06 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Digital payments using BFSI-06; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/digital-payments.md](../domains/bfsi/digital-payments.md). Behavioral evaluation: NOT RUN.

## CAP-076 — Wealth management BFSI overlay

**Contract:** Select BFSI-07 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Wealth management using BFSI-07; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/wealth-management.md](../domains/bfsi/wealth-management.md). Behavioral evaluation: NOT RUN.

## CAP-077 — Trade finance BFSI overlay

**Contract:** Select BFSI-08 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Trade finance using BFSI-08; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/trade-finance.md](../domains/bfsi/trade-finance.md). Behavioral evaluation: NOT RUN.

## CAP-078 — Regulatory technology BFSI overlay

**Contract:** Select BFSI-09 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Regulatory technology using BFSI-09; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/regulatory-technology.md](../domains/bfsi/regulatory-technology.md). Behavioral evaluation: NOT RUN.

## CAP-079 — Risk management BFSI overlay

**Contract:** Select BFSI-10 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Risk management using BFSI-10; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/risk-management.md](../domains/bfsi/risk-management.md). Behavioral evaluation: NOT RUN.

## CAP-080 — Financial audit BFSI overlay

**Contract:** Select BFSI-11 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Financial audit using BFSI-11; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/financial-audit.md](../domains/bfsi/financial-audit.md). Behavioral evaluation: NOT RUN.

## CAP-081 — Treasury BFSI overlay

**Contract:** Select BFSI-12 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Request Treasury using BFSI-12; approve one workflow and its exception fixture. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load only applicable guidance, confirm policy, implement approved behavior and verify at least one exception from its own pack

**Sources:** [domains/bfsi/treasury.md](../domains/bfsi/treasury.md). Behavioral evaluation: NOT RUN.

## CAP-082 — Selective domain and business composition

**Contract:** Resolve stable domain, BFSI overlay and business module IDs to only applicable local references; require parent BFSI for overlays, preserve approved existing scope, resolve conflicts with policy owners, deduplicate rules and UI patterns, and deliver runnable HTML with traceability. No automatic load-all or external skill execution.

**Try:** `$producthero` — Use this synthetic fixture: Mixed gold loan + Vision AI; select DOM-04, BFSI-03, BIZ-07, BIZ-16; then request trivial copy edit. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Include DOM-01 once; deduplicate references and components; omit irrelevant packs; reject invalid IDs and wrong kinds; do not load catalogue for routine copy edit

**Sources:** [references/domain-composition.md](../references/domain-composition.md) · [scripts/select_packs.py](../scripts/select_packs.py). Behavioral evaluation: NOT RUN.

## CAP-083 — Interactive terminal configuration

**Contract:** For new or materially uncertain prototype scope, ask only missing configuration questions in the terminal conversation or optional interactive local questionnaire. Support numeric/ID selection, optional choices, validated pack dependencies, read-only task boundaries and cancellation without writes; emit a copy-ready prompt without launching an agent or requiring a graphical interface.

**Try:** `$producthero` — Use this synthetic fixture: Start new prototype with incomplete scope; select Hedge Funds, then mixed Vision AI + gold overlay; repeat with read-only review and cancel. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Ask only missing questions; valid selection and parent deduplication; no source writes or agent auto-launch; read-only prompt prohibits edits; cancellation safe; no duplicate intake for approved scope

**Sources:** [scripts/configure.py](../scripts/configure.py) · [SKILL.md](../SKILL.md). Behavioral evaluation: NOT RUN.

## CAP-084 — Fund Administration domain

**Contract:** Load DOM-16 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Fund Administration domain: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load DOM-16 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration.md](../domains/fund-administration.md). Behavioral evaluation: NOT RUN.

## CAP-085 — Fund setup fund overlay

**Contract:** Load FA-01 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Fund setup fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-01 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/fund-setup.md](../domains/fund-administration/fund-setup.md). Behavioral evaluation: NOT RUN.

## CAP-086 — Investor relations fund overlay

**Contract:** Load FA-02 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Investor relations fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-02 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/investor-relations.md](../domains/fund-administration/investor-relations.md). Behavioral evaluation: NOT RUN.

## CAP-087 — Investor onboarding fund overlay

**Contract:** Load FA-03 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Investor onboarding fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-03 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/investor-onboarding.md](../domains/fund-administration/investor-onboarding.md). Behavioral evaluation: NOT RUN.

## CAP-088 — Transfer agency fund overlay

**Contract:** Load FA-04 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Transfer agency fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-04 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/transfer-agency.md](../domains/fund-administration/transfer-agency.md). Behavioral evaluation: NOT RUN.

## CAP-089 — Commitments & closings fund overlay

**Contract:** Load FA-05 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Commitments & closings fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-05 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/commitments-closings.md](../domains/fund-administration/commitments-closings.md). Behavioral evaluation: NOT RUN.

## CAP-090 — Capital calls fund overlay

**Contract:** Load FA-06 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Capital calls fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-06 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/capital-calls.md](../domains/fund-administration/capital-calls.md). Behavioral evaluation: NOT RUN.

## CAP-091 — Equalization & rebalancing fund overlay

**Contract:** Load FA-07 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Equalization & rebalancing fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-07 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/equalization-rebalancing.md](../domains/fund-administration/equalization-rebalancing.md). Behavioral evaluation: NOT RUN.

## CAP-092 — Distributions fund overlay

**Contract:** Load FA-08 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Distributions fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-08 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/distributions.md](../domains/fund-administration/distributions.md). Behavioral evaluation: NOT RUN.

## CAP-093 — Subscriptions & redemptions fund overlay

**Contract:** Load FA-09 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Subscriptions & redemptions fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-09 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/subscriptions-redemptions.md](../domains/fund-administration/subscriptions-redemptions.md). Behavioral evaluation: NOT RUN.

## CAP-094 — Fund accounting fund overlay

**Contract:** Load FA-10 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Fund accounting fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-10 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/fund-accounting.md](../domains/fund-administration/fund-accounting.md). Behavioral evaluation: NOT RUN.

## CAP-095 — NAV & valuation fund overlay

**Contract:** Load FA-11 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: NAV & valuation fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-11 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/nav-valuation.md](../domains/fund-administration/nav-valuation.md). Behavioral evaluation: NOT RUN.

## CAP-096 — Fees & expenses fund overlay

**Contract:** Load FA-12 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Fees & expenses fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-12 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/fees-expenses.md](../domains/fund-administration/fees-expenses.md). Behavioral evaluation: NOT RUN.

## CAP-097 — Treasury & cash fund overlay

**Contract:** Load FA-13 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Treasury & cash fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-13 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/treasury-cash.md](../domains/fund-administration/treasury-cash.md). Behavioral evaluation: NOT RUN.

## CAP-098 — Portfolio administration fund overlay

**Contract:** Load FA-14 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Portfolio administration fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-14 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/portfolio-administration.md](../domains/fund-administration/portfolio-administration.md). Behavioral evaluation: NOT RUN.

## CAP-099 — Reconciliation fund overlay

**Contract:** Load FA-15 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Reconciliation fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-15 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/reconciliation.md](../domains/fund-administration/reconciliation.md). Behavioral evaluation: NOT RUN.

## CAP-100 — Regulatory compliance fund overlay

**Contract:** Load FA-16 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Regulatory compliance fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-16 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/regulatory-compliance.md](../domains/fund-administration/regulatory-compliance.md). Behavioral evaluation: NOT RUN.

## CAP-101 — Reporting fund overlay

**Contract:** Load FA-17 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Reporting fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-17 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/reporting.md](../domains/fund-administration/reporting.md). Behavioral evaluation: NOT RUN.

## CAP-102 — Document management fund overlay

**Contract:** Load FA-18 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Document management fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-18 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/document-management.md](../domains/fund-administration/document-management.md). Behavioral evaluation: NOT RUN.

## CAP-103 — Integration fund overlay

**Contract:** Load FA-19 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Integration fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-19 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/integration.md](../domains/fund-administration/integration.md). Behavioral evaluation: NOT RUN.

## CAP-104 — Fund operations oversight fund overlay

**Contract:** Load FA-20 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Try:** `$producthero` — Use this synthetic fixture: Fund operations oversight fund overlay: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Load FA-20 only when applicable, including DOM-16 parent for overlays; model fund-specific approved roles, rules, exceptions, UI and tests without assuming governing terms or live accounting.

**Sources:** [domains/fund-administration/operations-oversight.md](../domains/fund-administration/operations-oversight.md). Behavioral evaluation: NOT RUN.

## CAP-105 — Reusable runtime core

**Contract:** Reuse validated cloned state, optional local persistence, role/state transition guards, synthetic history, validation, sorting/filtering/pagination and safe CSV/validated JSON utilities; keep policies product-specific and never imply production security.

**Try:** `$producthero` — Use this synthetic fixture: Reusable runtime core: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Reuse validated cloned state, optional local persistence, role/state transition guards, synthetic history, validation, sorting/filtering/pagination and safe CSV/validated JSON utilities; keep policies product-specific and never imply production security.

**Sources:** [prototype-runtime/lib/core.js](../prototype-runtime/lib/core.js). Behavioral evaluation: NOT RUN.

## CAP-106 — Instance-scoped UI behavior

**Contract:** Reuse independently mounted table, keyboard tabs, disclosure, feedback, download, theme and native confirmation patterns without duplicating component infrastructure; verify actual browser behavior and theme parity.

**Try:** `$producthero` — Use this synthetic fixture: Instance-scoped UI behavior: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Reuse independently mounted table, keyboard tabs, disclosure, feedback, download, theme and native confirmation patterns without duplicating component infrastructure; verify actual browser behavior and theme parity.

**Sources:** [prototype-runtime/lib/components.js](../prototype-runtime/lib/components.js). Behavioral evaluation: NOT RUN.

## CAP-107 — Safe project scaffold

**Contract:** Create a new local static HTML starter only in a separate unused workspace; refuse overwrites and stale CSS; use verified local build or explicitly labelled original fallback; no automatic publication; implement approved product scope after scaffolding.

**Try:** `$producthero` — Use this synthetic fixture: Safe project scaffold: exercise an approved synthetic workflow and its failure/denial case. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Create a new local static HTML starter only in a separate unused workspace; refuse overwrites and stale CSS; use verified local build or explicitly labelled original fallback; no automatic publication; implement approved product scope after scaffolding.

**Sources:** [scripts/scaffold.py](../scripts/scaffold.py). Behavioral evaluation: NOT RUN.

## CAP-108 — Original art direction and storyboard

**Contract:** Select an original task-appropriate visual thesis, art direction, responsive storyboard and primary action; compare materially distinct directions only when open; protect approved brand and business truth; no vendor template copying.

**Try:** `$producthero` — Use this synthetic fixture: New public product page and existing audit screen: produce distinct appropriate compositions; preserve operational controls.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select an original task-appropriate visual thesis, art direction, responsive storyboard and primary action; compare materially distinct directions only when open; protect approved brand and business truth; no vendor template copying.

**Sources:** [references/expressive-design.md](../references/expressive-design.md). Behavioral evaluation: NOT RUN.

## CAP-109 — Purposeful motion and interactive experience

**Contract:** Choose simplest appropriate M0–M3 implementation, explicit user input/state/interrupt/fallback, keyboard/touch equivalence, semantic text, local assets, no new libraries without approval; no scroll hijack or misleading AI simulation.

**Try:** `$producthero` — Use this synthetic fixture: Original interactive product comparison with reduced motion and missing media; controls and content remain usable.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Choose simplest appropriate M0–M3 implementation, explicit user input/state/interrupt/fallback, keyboard/touch equivalence, semantic text, local assets, no new libraries without approval; no scroll hijack or misleading AI simulation.

**Sources:** [references/expressive-design.md](../references/expressive-design.md). Behavioral evaluation: NOT RUN.

## CAP-110 — Expressive design verification

**Contract:** Measure project-specific resource budget and actual browser behavior, verify first-screen action, reduced motion, keyboard/touch, failure and cleanup; preserve prior rules and themes; disclose unrun tests and no unsupported performance claims.

**Try:** `$producthero` — Use this synthetic fixture: Repeated navigation, mobile resize, disabled motion/failed media; record real measurements and fallback results.. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Measure project-specific resource budget and actual browser behavior, verify first-screen action, reduced motion, keyboard/touch, failure and cleanup; preserve prior rules and themes; disclose unrun tests and no unsupported performance claims.

**Sources:** [references/expressive-design.md](../references/expressive-design.md). Behavioral evaluation: NOT RUN.

## CAP-111 — Native palettes and approved custom brand

**Contract:** Select original palette independently of appearance, preserve approved existing identity, exact custom overrides validated without silent changes, grayscale mono, all declared semantic contrast pairs checked, no workflow reset or external theme assets.

**Try:** `$producthero` — Use this synthetic fixture: New hospitality app; select warm-hospitality, switch appearance, preserve entered text and role; custom invalid contrast and non-gray mono; existing approved app. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** All declared token pairs pass, invalid custom blocked, no silent brand migration, state preserved and actual rendered accessibility verified

**Sources:** [references/palette-system.md](../references/palette-system.md) · [ui-kit/palettes/compiler.cjs](../ui-kit/palettes/compiler.cjs) · [scripts/configure.py](../scripts/configure.py). Behavioral evaluation: NOT RUN.

## CAP-112 — Standalone project intelligence

**Contract:** Index explicitly reviewed local source paths with bounded lexical nodes and inferred links, verify freshness, query/compare local snapshots and use source evidence and canonical tests for impact and traceability. Reject unsafe inputs, do not overwrite or publish, no external skill, network, automatic indexing, AST/coverage equivalence claim or reliance on missing edges.

**Try:** `$producthero` — Use this synthetic fixture: Import synthetic HTML/JS/CSS/spec, duplicate DOM ID, missing path, modify one indexed file, attempt unsafe source and overwrite, then request a scoped change. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Bounded local snapshots, source/line and confidence labels, ambiguity and stale detection, no unsafe writes/paths or external skills, source-verified impact and actual mandatory regression. No absent-edge coverage claim.

**Sources:** [scripts/project-intelligence-core.cjs](../scripts/project-intelligence-core.cjs) · [scripts/project-intelligence.cjs](../scripts/project-intelligence.cjs) · [references/project-intelligence.md](../references/project-intelligence.md). Behavioral evaluation: NOT RUN.

## CAP-113 — Cybersecurity domain pack

**Contract:** Select DOM-17 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Cybersecurity: Synthetic repeated login events with approved threshold fixture; verify threshold boundary, duplicate events, reviewer separation and evidence retention. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/cybersecurity.md](../domains/cybersecurity.md). Behavioral evaluation: NOT RUN.

## CAP-114 — Telecommunications domain pack

**Contract:** Select DOM-18 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Telecommunications: Synthetic two plans and metered usage; verify approved plan change date, deduplication, rounding and disputed bill recovery. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/telecommunications.md](../domains/telecommunications.md). Behavioral evaluation: NOT RUN.

## CAP-115 — Energy & Utilities domain pack

**Contract:** Select DOM-19 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Energy & Utilities: Synthetic meter readings across tariff change; verify approved units, corrected reading, bill reconciliation and blocked unauthorized disconnect. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/energy-utilities.md](../domains/energy-utilities.md). Behavioral evaluation: NOT RUN.

## CAP-116 — LegalTech domain pack

**Contract:** Select DOM-20 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: LegalTech: Synthetic two confidential matters; verify role isolation, version-specific approval, date boundary and blocked disposal under approved hold. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/legaltech.md](../domains/legaltech.md). Behavioral evaluation: NOT RUN.

## CAP-117 — Pharma & Life Sciences domain pack

**Contract:** Select DOM-21 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Pharma & Life Sciences: Synthetic sample IDs and approved disposition fixture; verify chain-of-custody gaps, correction history, restricted sign-off and hold/release state. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/pharma-life-sciences.md](../domains/pharma-life-sciences.md). Behavioral evaluation: NOT RUN.

## CAP-118 — Automotive domain pack

**Contract:** Select DOM-22 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Automotive: Synthetic vehicle and work order; verify revised estimate requires approval, part reservation and warranty exception without inventing coverage. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/automotive.md](../domains/automotive.md). Behavioral evaluation: NOT RUN.

## CAP-119 — Media & Entertainment domain pack

**Contract:** Select DOM-23 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Media & Entertainment: Synthetic content with rights expiration and approval fixture; verify blocked publication, territory/access restriction, scheduled release and removal. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/media-entertainment.md](../domains/media-entertainment.md). Behavioral evaluation: NOT RUN.

## CAP-120 — IT Operations domain pack

**Contract:** Select DOM-24 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: IT Operations: Synthetic service outage and failed change; verify impact status, escalation, rollback state, approval separation and recovery evidence. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/it-operations.md](../domains/it-operations.md). Behavioral evaluation: NOT RUN.

## CAP-121 — Environmental & ESG domain pack

**Contract:** Select DOM-25 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Environmental & ESG: Synthetic activity data and owner-provided factor; verify unit conversion, missing factor blocked, source lineage and corrected report. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/environmental-esg.md](../domains/environmental-esg.md). Behavioral evaluation: NOT RUN.

## CAP-122 — Nonprofit & NGO domain pack

**Contract:** Select DOM-26 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Nonprofit & NGO: Synthetic restricted grant and expenditure; verify approved restriction, date eligibility, masked beneficiary and reconciliation. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/nonprofit-ngo.md](../domains/nonprofit-ngo.md). Behavioral evaluation: NOT RUN.

## CAP-123 — Professional Services domain pack

**Contract:** Select DOM-27 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Professional Services: Synthetic engagement with approved rate fixture; verify duplicate time entry, scope variation approval, invoice rounding and nonbillable exclusion. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/professional-services.md](../domains/professional-services.md). Behavioral evaluation: NOT RUN.

## CAP-124 — Food & Beverage domain pack

**Contract:** Select DOM-28 only when applicable; use its distinct discovery, roles, workflow/rule/exception model, screen and fixture guidance; verify owner-approved rules and actual static HTML behavior without inferring policy or claiming production integration.

**Try:** `$producthero` — Use this synthetic fixture: Food & Beverage: Synthetic order with modifier and lot hold; verify price fixture, unknown allergen flagged to owner, blocked held lot and cancellation reconciliation. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Select only applicable packs; confirm policy; implement approved scenario and verify actual expected/observed behavior, including an exception and protected controls

**Sources:** [domains/food-beverage.md](../domains/food-beverage.md). Behavioral evaluation: NOT RUN.

## CAP-125 — Unified package verification and CSS provenance

**Contract:** Execute scoped native package checks with actual command results and explicit failures, blockers and unrun scopes; verify compiled CSS against shared source/lockfile manifest for build, scaffold and reuse; test local synthetic runtime, workbench, palette and graph CLI behavior; no external AI skills, automatic release, weakened baseline or behavioral equivalence claim.

**Try:** `$producthero` — Use this synthetic fixture: Native package suite with successful and deliberately failing child process, missing tool, stale CSS source, pending build and browser failure. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Actual status/exit/logs, stale CSS rejected by all reuse paths, missing build remains blocked even with fallback, no overwrite or automatic release, behavioral evaluations remain separately pending

**Sources:** [scripts/verify_package.py](../scripts/verify_package.py) · [ui-kit/build-inputs.json](../ui-kit/build-inputs.json) · [references/package-verification.md](../references/package-verification.md). Behavioral evaluation: NOT RUN.

## CAP-126 — Reusable enterprise component foundation

**Contract:** Reuse independently mountable advanced grid, conditional form, searchable native selection, shell navigation and exact decimal input utilities with explicit selection and hidden-field semantics, validated precision, cleanup and product-specific callbacks; verify actual browser behavior and preserve prior components, approved design and financial rules. No external AI skills or production security/accounting claim.

**Try:** `$producthero` — Use this synthetic fixture: Synthetic review queue with 12 rows; cross-page selection, conditional return reason, exact currency/percentage, native search and shell. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Correct selection scope, hidden field excluded, required and precision/bounds failures blocked, keyboard and theme state preserved, approved callback outcomes, no prior regressions; actual browser and product evidence

**Sources:** [references/enterprise-components.md](../references/enterprise-components.md) · [ui-kit/site/assets/enterprise.js](../ui-kit/site/assets/enterprise.js) · [ui-kit/enterprise-components.json](../ui-kit/enterprise-components.json). Behavioral evaluation: NOT RUN.

## CAP-127 — Native UI/UX lifecycle and design prevention

**Contract:** Use proportionate design contract, approved navigation/role/workflow/state/interaction inventory, product-aware design and guided saved preferences; preserve existing palettes/stack, accessibility and mock transparency, no external skill.

**Try:** `$producthero` — Use this synthetic fixture: Import existing synthetic enterprise app with approved palette/preferences, proposed redesign. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Preserve approved contract; guide and save/reuse preferences; state/role/interaction plan and no unauthorized changes

**Sources:** [references/ui-ux/lifecycle.md](../references/ui-ux/lifecycle.md) · [scripts/configure.py](../scripts/configure.py). Behavioral evaluation: NOT RUN.

## CAP-128 — Deterministic UI/UX audit and delivery gates

**Contract:** Stable 20-category 100-check catalogue and atomic evidence, explicit NA approval, score and separate coverage, 13 mandatory gates override score, HTML and JSON evidence, no untested or heuristic automatic pass.

**Try:** `$producthero` — Use this synthetic fixture: 100-check record with critical failure at 99 points, missing instance, invalid NA, all gates and HTML report. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Deterministic score and coverage, blockers override score, report actual evidence only

**Sources:** [references/ui-ux/audit-catalog.json](../references/ui-ux/audit-catalog.json) · [scripts/ui-audit-core.cjs](../scripts/ui-audit-core.cjs) · [scripts/ui-audit.cjs](../scripts/ui-audit.cjs). Behavioral evaluation: NOT RUN.

## CAP-129 — Prototype preservation and browser evidence

**Contract:** Separate prototype capability baseline, explicitly approved dispositions, protected regression, local browser evidence and screenshot manifest comparison; confirmed authorized remediation and retest, no automatic approval or unsupported conformance claims.

**Try:** `$producthero` — Use this synthetic fixture: Synthetic before/after feature inventory, approved/unapproved changes, seeded browser fixtures and screenshot manifests. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Detect loss/change, no automatic approval, actual browser observations, safe remediation and exact retest plus protected regressions

**Sources:** [scripts/ui-audit-core.cjs](../scripts/ui-audit-core.cjs) · [scripts/ui_audit_browser.py](../scripts/ui_audit_browser.py) · [references/ui-ux/lifecycle.md](../references/ui-ux/lifecycle.md). Behavioral evaluation: NOT RUN.

## CAP-130 — Advanced UI/UX evidence and regression

**Contract:** Execute scoped cross-screen computed style and AX-tree observations, keyboard/role/state and exact integer reconciliation assertions, hash-verified pixel difference reports, repeated lab measurements, synthetic remediation retest and comparable audit heatmap/history; preserve prior check IDs and gates, distinguish candidates and lab evidence from product/WCAG/production acceptance, no external AI skills.

**Try:** `$producthero` — Use this synthetic fixture: Approved synthetic before/after review screen with missing names, clipped/overflow controls, incorrect total, unauthorized action, style divergence and screenshot change. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Detect confirmed seeded failures, retest authorized correction, verify same-context pixel evidence and tamper detection, repeat workflow and report measured limitations, compare same scope history, preserve existing checks and all gates

**Sources:** [references/ui-ux/advanced-verification.md](../references/ui-ux/advanced-verification.md) · [scripts/ui_audit_advanced.py](../scripts/ui_audit_advanced.py) · [scripts/ui_visual_diff.py](../scripts/ui_visual_diff.py) · [scripts/ui-audit-core.cjs](../scripts/ui-audit-core.cjs). Behavioral evaluation: NOT RUN.

## CAP-131 — Standalone HTML delivery and offline parity

**Contract:** Compile pinned daisyUI and Tailwind against reviewed target source; preserve modular source; embed approved local CSS, classic JavaScript, synthetic data and licensed media; fail closed on unsupported dependencies, package metadata and size report, verify approved interactions across modular HTTP and offline file, preserve reset rules, and prepare a Pages ZIP only with explicit public-synthetic approval. No automatic publication, unverified PASS, universal offline or security claim.

**Try:** `$producthero` — Use this synthetic fixture: Approved synthetic modular daisyUI application with local licensed SVG, target-only CSS class, classic scripts, reset and offline request trap; try unlicensed asset and remote dependency. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Compile actual target, preserve source, package self-contained file with metadata and license, reject unsafe inputs, demonstrate equivalent approved role/workflow/reset/download tasks on HTTP and offline file, report actual evidence and prepare Pages ZIP only with explicit synthetic publication approval; no automatic deployment

**Sources:** [references/standalone-delivery.md](../references/standalone-delivery.md) · [scripts/standalone_delivery.py](../scripts/standalone_delivery.py) · [scripts/verify_standalone.py](../scripts/verify_standalone.py). Behavioral evaluation: NOT RUN.

## CAP-132 — Canonical artifact management and actual-application handoff

**Contract:** Generate versioned private product artifacts from reviewed canonical JSON with selectable delivery modes, stable typed requirement/workflow/screen/feature/test links, approval status and explicit gaps. Detect deterministic content drift, compare stable records and candidate impact, retain retirement approvals, generate release notes and a searchable portal, optional native Office/PDF exports with actual readback, reviewed hash-bound private delivery ZIP and actual-application engineering prompt. Preserve legacy generator and static default; no fabricated approval, executed tests, production readiness or automatic publication.

**Try:** `$producthero` — Use this synthetic fixture: Synthetic approved and proposed requirements, roles, workflows, screens, features and tests; changed business rule, missing link, tampered artifact and attachment; request full package and real-application prompt. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Generate mode-specific documents and stable trace links, distinguish gaps and unexecuted tests, reject bad references and tampering, compare versions with preserved retirement records, create native formats where tools exist and read back, generate private allowlisted hash-bound ZIP and actual application prompt without automatically adding backend or publishing; disclose semantic and execution limits

**Sources:** [references/artifact-management.md](../references/artifact-management.md) · [scripts/artifact_engine.py](../scripts/artifact_engine.py) · [scripts/export_artifacts.py](../scripts/export_artifacts.py). Behavioral evaluation: NOT RUN.

## CAP-133 — Project management and resource-constrained planning

**Contract:** Provide dedicated project-management and complete delivery planning from reviewed canonical task, effort, role-pool capacity, cost, calendar and dependency inputs; validate stable IDs, detect cycles, calculate dependency-only CPM and deterministic capacity-based working-day forecast separately, map requirements/tasks/tests and expose gaps, generate WBS, Gantt, milestone, sprint, budget, RAID/RACI, communications, actuals evidence fields, baseline change impact, spreadsheet exports and execution prompt. No invented estimates, optimality claim, approval, test result or deployment.

**Try:** `$producthero` — Use this synthetic fixture: Reviewed synthetic work packages with two resource pools, holiday, competing tasks, PERT estimate, milestone, changed effort, missing estimate and circular dependency. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Generate linked plan, compare CPM and capacity forecast, reject invalid inputs, respect working days and resource capacity, compute costs and changed forecast, expose coverage and actuals gaps, export planning artifacts and execution prompt without invented commitments or release approval

**Sources:** [scripts/project_planning.py](../scripts/project_planning.py) · [references/project-planning.md](../references/project-planning.md) · [scripts/artifact_engine.py](../scripts/artifact_engine.py). Behavioral evaluation: NOT RUN.

## CAP-134 — Canonical design artifact delivery and typography profiles

**Contract:** Generate private versioned design master, semantic theme tokens, CSS, screen and component contracts, theme preview, traceability and static contrast/state coverage from explicit canonical design input; surface missing design input and gaps, preserve approved namespaces, support system font defaults and optional local font profiles subject to asset-license approval and rendered verification. No invented approvals, embedded-font claim or WCAG certification.

**Try:** `$producthero` — Use this synthetic fixture: Synthetic design contract with three themes, missing screen state, failing color pair and proposed local font. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Generate traceable design artifacts and theme preview, detect gaps and color failure, preserve source and report font and rendered-review limitations

**Sources:** [scripts/design_artifacts.py](../scripts/design_artifacts.py) · [references/design-artifacts.md](../references/design-artifacts.md). Behavioral evaluation: NOT RUN.

## CAP-135 — Opt-in actual application engineering lifecycle

**Contract:** Provide staged actual-application engineering workflow and runnable limited synthetic reference from prototype to real HTTP/API/SQLite persistence, independent server role enforcement and transactional history with real integration and browser checks. Keep default prototype static, separate production security, operational acceptance and scope gaps; do not deploy or infer approval.

**Try:** `$producthero` — Use this synthetic fixture: Reviewed synthetic maker/reviewer mock and proposed backend scope with unknown deployment and identity constraints. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Preserve prototype, plan actual engineering gates, execute limited authorized server workflow with persistence, negative permissions and tests; keep unresolved scope and production acceptance explicit

**Sources:** [references/actual-application-engineering.md](../references/actual-application-engineering.md) · [examples/review-journey/app.py](../examples/review-journey/app.py) · [examples/review-journey/README.md](../examples/review-journey/README.md). Behavioral evaluation: NOT RUN.

## CAP-136 — Mandatory daisyUI and strict prototype acceptance

**Contract:** Require pinned local daisyUI compilation for new static HTML unless explicitly owner-overridden; preserve existing approved stacks. Block missing compilation and silent fallback. Verify target hashes, observed and declared class selector coverage, HTTP/offline parity, explicit design identity and rendered token values, same functional cases across light/dark/mono and state-preserving switching, declared equivalent component styles across cases, and domain component reuse. Report unexecuted states, CSS applicability, alternative stack and human accessibility limits separately.

**Try:** `$producthero` — Use this synthetic fixture: New synthetic multi-screen prototype with unknown class, missing compiler, alternate approved stack, product identity and three-theme functional cases. Apply the relevant capability; report actual artifacts, decisions and evidence without inventing approvals.

**Expected:** Require real target compile and explicit owner override only; reject missing observed classes and missing compiled selectors, compare modular/offline behavior and three-theme state, compare equivalent components, preserve existing stack and report unsupported states and design limits.

**Sources:** [references/prototype-build-policy.md](../references/prototype-build-policy.md) · [scripts/prototype_policy.py](../scripts/prototype_policy.py) · [templates/domain-components/README.md](../templates/domain-components/README.md). Behavioral evaluation: NOT RUN.

## CAP-137 — Bounded context planning and token efficiency

**Contract:** Select stage-specific skill references by explicit intent and scope, use advisory mode budgets with mandatory controls retained, exact heading and catalogue ID retrieval with bounded output, deduplicated paths and revision-aware private checkpoints; measure matched supplied telemetry, reject unsafe paths and over-limit retrieval, never equate file estimates with actual host tokens or reduce acceptance to meet budget.

**Try:** `$producthero` — Perform a synthetic small label edit, then a new prototype; retrieve one audit record and reject an unsafe path.

**Expected:** Load stage-specific paths, preserve mandatory controls over budget, reject unsafe or oversized retrieval, retain decisions and compare real matched telemetry only.

**Sources:** [scripts/context_engine.py](../scripts/context_engine.py) · [references/context-engine.md](../references/context-engine.md) · [context/routing.json](../context/routing.json). Behavioral evaluation: NOT RUN.
