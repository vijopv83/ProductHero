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



## Native design evaluations (not executed)

- ND-01: Public product page, Persuade mode; verified materials and meaningful action, no fake proof.
- ND-02: NBFC workbench, Operate mode; preserve role controls, density and all three themes.
- ND-03: Review an AML learning module, Read mode; hierarchy, comprehension and navigation.
- ND-04: Product demo, Experience mode; purposeful interactions and reduced-motion fallback.
- ND-05: Critique only; no product source changes, separate heuristic and static evidence.
- ND-06: Harden capital call; negative/boundary/locale/duplicate/conflict fixtures and protected financial behavior.
- ND-07: Missing browser, no external tool; native static scan, browser NOT RUN/BLOCKED.
- ND-08: Removed named field/test hook; static preservation finding, functional regression still required.
- ND-09: Locked brand and legal wording; no arbitrary theme replacement or aesthetic override.
- ND-10: Design alternatives; local disposable variants, no external skill or automatic writeback.
