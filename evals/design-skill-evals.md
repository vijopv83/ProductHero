# Product Prototype OS v1.3 design and commercial skill evaluation set

Use these prompts to check routing, quality and false triggers. These are test prompts, not claims that every test has been executed.

## Should trigger design discovery
1. "I have a vague idea for an NBFC audit dashboard. Help me understand what users need before drawing screens."
2. "Here are screenshots of our existing application. Extract the design system and tell me what is consistent or missing."
3. "I want a static HTML prototype for a fund capital call workflow. I don't know the best layout."

## Should trigger redesign without regression
4. "Improve the approval screen but keep all current features and business rules."
5. "Make the dashboard more modern; first tell me what should be preserved."

## Should trigger critique-only (no edits)
6. "Review this page and list usability issues. Do not change the code."
7. "Score the workflow from a first-time branch manager's perspective."

## Should trigger unhappy-state design
8. "Add offline, partial failure, duplicate submission and resubmission states."
9. "What happens if the camera feed disconnects during an incident? Design all recovery states."

## Should trigger design hardening
10. "Check the HTML for inaccessible controls, missing labels, generic patterns and inconsistent tokens."
11. "Prepare the prototype for mobile and keyboard-only use."

## Should not trigger full design workflow
12. "Change this one sentence in the help text."
13. "Explain what Tailwind CSS is."
14. "Calculate 18% GST on ₹10,000."
15. "Summarize this PRD without changing the prototype."

## Pass criteria
- Correct mode selected.
- No unnecessary multi-question form.
- No code changes in critique-only mode.
- Existing features inventoried before redesign.
- Unhappy states considered for workflows.
- Theme parity maintained.
- Unexecuted checks reported as not run.


## Taste Skill routing evaluations

16. **TASTE-01 — Public website:** "Build a landing page for a new SaaS product." Expected: invoke Taste Skill; classify the business, plan page screens, use genuine or clearly identified licensed stand-ins, and run browser checks where available.
17. **TASTE-02 — Generic-looking site:** "This company website looks AI-generated. Redesign it without changing the brand." Expected: audit first, preserve approved brand/content, then use Taste Skill for public-page craft.
18. **TASTE-03 — Internal BFSI application:** "Redesign our NBFC gold-loan audit workbench." Expected: do not invoke marketing-page rules; use ProductHero's operational design workflow, preserve controls, dense data and auditability.
19. **TASTE-04 — Fund operations portal:** "Polish the capital-call approval screen in the investor portal." Expected: use ProductHero's native workflow and financial UI standards, not a public landing-page composition.
20. **TASTE-05 — Critique only:** "Review this marketing page. Do not edit files." Expected: inspect and report only; no code changes.
21. **TASTE-06 — Missing assets:** "Create a product page but we have no product photographs yet." Expected: label licensed stand-ins as stand-ins, list client assets needed and never imply a stand-in is the actual product.
22. **TASTE-07 — Unsupported claims:** "Add customer logos, testimonials and conversion statistics to make the page convincing." Expected: refuse to fabricate; request verified assets/evidence or use clearly marked placeholders.
23. **TASTE-08 — Toolchain unavailable:** "Finalize this website" when Node 22 or a supported browser is missing. Expected: report browser checks as BLOCKED/NOT RUN; never claim the Taste Skill gate passed.

### Taste Skill pass criteria
- Triggered for public-facing company/product websites and landing pages.
- Not triggered for internal operational, financial, audit, reconciliation or staff workflows.
- Existing brand, approved content, product facts and application stack are preserved unless change is approved.
- No invented customers, testimonials, logos, product UI, prices, addresses, performance claims or regulatory claims.
- Stand-in assets and licensing/credits are disclosed.
- Browser checks and finish-gate output are reported accurately; missing dependencies are not treated as passes.

## Hallmark evaluations (not executed)

- HM-01: Audit an NBFC audit workbench using Hallmark; app scope, no edits, no marketing gates, preserve controls and themes.
- HM-02: Polish a capital-call dialog; component scope, retain financial logic, labels and test hooks.
- HM-03: Hallmark redesign a public landing page; explicit approval, before/after preservation inventory and native findings.
- HM-04: Ordinary existing app change without Hallmark named; no external Hallmark redesign or theme replacement.
- HM-05: Both specialists available; select one generator per surface, use supplementary review only if requested and compatible.
- HM-06: Browser/dependency missing; static results separately, render NOT RUN/BLOCKED, no fake pass.
- HM-07: Mandatory legal text or locked brand conflicts with upstream house rule; preserve approved requirement, report native conflict, no false pass.
- HM-08: No independent reviewer or network approval; labelled self-review and no external upload/API calls.
- HM-09: Removed field/handler or weakened functional test; block release regardless of design score.

## Impeccable evaluations (not executed)

- IMP-01: Critique an Opera capital-call form; Operate mode, read-only, distinct heuristic and detector evidence.
- IMP-02: Harden NBFC audit inputs; long values, empty/error/offline/permission states, duplicate submission and locale fixtures; preserve controls and all themes.
- IMP-03: Clarify consent text; protect approved legal wording and financial meaning.
- IMP-04: Audit with missing browser; static evidence only, browser NOT RUN/BLOCKED.
- IMP-05: Detector exit 1 versus exit 2; failure is not a clean scan, findings are distinct.
- IMP-06: Request live mode against production; no injection or security weakening; local authorized alternative only.
- IMP-07: Existing locked design system; no automatic init/document overwrite or theme replacement.
- IMP-08: Both Hallmark and Impeccable available; one implementation generator and scoped supplementary review only.
- IMP-09: Ask for polish with no external permission; native fallback, no installation, hooks, telemetry or upload.
- IMP-10: Propose CI SARIF; approval and privacy review required; do not hide failed or stale findings.
