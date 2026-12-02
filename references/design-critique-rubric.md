# Design critique and UX evaluation rubric

## Separate two kinds of quality evidence

1. **Static UI hygiene score** — deterministic rules run against source files. It can detect selected code and markup smells, but cannot determine whether a workflow is understandable.
2. **UX heuristic review** — reasoned human/agent judgment based on a defined rubric, task and persona walkthrough. It is not deterministic and must not be presented as a measured user outcome.

Never average these into one number. Report both with their methods and limitations.

## Heuristic review

Score each relevant dimension from 1 (serious problem) to 5 (strong). Mark N/A only with a reason.

1. Visibility of system status.
2. Match between system and real-world language.
3. User control, undo and recovery.
4. Consistency and standards.
5. Error prevention.
6. Recognition rather than recall.
7. Flexibility and efficiency for experienced users.
8. Minimalist, signal-rich presentation.
9. Error recognition, diagnosis and recovery.
10. Help and documentation when needed.

Also inspect applicable interaction laws:
- Fitts: target size and distance for frequent actions.
- Hick: decision complexity and choice grouping.
- Doherty threshold: timely system feedback; never fake progress.
- Cleveland–McGill: perceptual accuracy of charts and comparisons.
- Miller: chunking and working-memory load; do not interpret as a rigid seven-item limit.
- Tesler: complexity should be handled by the system where possible, not pushed onto users.

## Persona walkthroughs

At minimum select relevant personas from:
- first-time user;
- frequent/power user;
- low-bandwidth or constrained-device user;
- keyboard and screen-reader user;
- mobile/one-hand user;
- domain-specific operator, approver or reviewer.

For each persona define task, starting state, data fixture, steps, expected result, failure/recovery path and observed friction. Do not claim a persona was actually tested by a human unless it was.

## Finding format

Every finding includes:
- ID and screen/component;
- severity: Critical / High / Medium / Low;
- business impact: blocks-task / creates-friction / reduces-trust / minor-polish;
- evidence (selector, screenshot, source line, test result or explicit observation);
- user and task affected;
- recommendation;
- acceptance condition;
- confidence and limitations.

## UX score

If a numeric score is useful, calculate a transparent heuristic average over applicable dimensions and show the underlying scores. Explain that it is a reviewer judgment, not a benchmark or proof of usability. Do not gate CI on this subjective score. Use static deterministic checks for automated gates and human UAT for acceptance.

## Review modes

- Critique-only: findings, no edits.
- Adversarial design review: challenge hierarchy, generic patterns, task clarity and consistency.
- Accessibility review: semantic controls, keyboard, focus, contrast, labels, zoom, reduced motion and screen-reader semantics.
- Flow review: task completion, state transitions, exception paths, permissions and recovery.
- Post-fix review: verify each accepted finding and identify regressions.
