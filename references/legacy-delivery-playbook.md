# Delivery playbook

## Discovery and management coaching
Ask the minimum high-value questions: business objective and success metric, actors, trigger, outcome, current process, business rules, exceptions, integrations, deadlines, and scope. Separate verified requirements, assumptions, proposals, and open decisions. Do not invent regulatory requirements; cite authoritative sources and effective dates when relevant. Help the manager prioritize by value, risk and dependency; identify MVP versus later release. Use a decision log, risks and dependencies, owner and due date where known. Challenge ambiguous requirements with concrete examples. Recommend a measurable acceptance gate rather than promising that a prototype is production-ready.

## Definition of ready
Each feature has a stable ID, actor, goal, preconditions, workflow, alternate paths, data fields, validations, state transitions, permission matrix, acceptance criteria and relevant dependencies. Explicitly mark any item that is unknown or not applicable. Define calculation inputs, rounding, currency, timing and source of truth. Use a transition table for stateful workflows: from, event, actor, condition, to, side effects and failure response. Include audit history, concurrency, duplicate submission, correction, retry, cancellation, escalation and recovery where relevant. Avoid implying backend guarantees from frontend demos.

## Plan template
- Goal, business value and non-goals
- Current baseline/version and observed behavior
- Proposed requirements and alternatives; impacted/unchanged feature IDs
- Screens/components, transitions, data, permissions, interfaces
- Risks, unknowns, decisions and owners
- Tasks in dependency order and acceptance/regression tests
- Explicit approval request; proposed release gate and rollback approach

## Persona simulation (not real usability testing)
Perform distinct reviews using synthetic personas: first-time customer, experienced operator, maker, checker, supervisor, developer, tester, accessibility user, and auditor where appropriate. For each, record task, starting state, expected outcome, observed behavior, evidence (screenshot/test result or explicitly hypothetical), confusion points, error recovery, severity and recommendation. Include unauthorized role attempts, missing mandatory fields, invalid values, duplicate clicks, rejection/resubmission, refresh/reset, empty list and small screens. Do not claim independent agents or real user participation unless actually used. Invite representative humans to confirm findings.

## Documentation contracts
PRD: goals, scope, personas, metrics, prioritization, assumptions, risks, dependencies, acceptance and out-of-scope.
SRS: numbered functional and nonfunctional requirements, workflow, fields, business rules, role permissions, state model, integrations and error handling. Separate demo behavior from target system requirements. Include security, performance, privacy and availability targets only as proposals unless approved.
Test cases: ID, linked requirement/feature, scenario, role, preconditions, data, steps, expected result, actual result, status and evidence. Mark not executed by default.
Traceability: requirement -> feature -> screen/selector -> test case -> result. Keep links stable and update all impacted artifacts. Report orphan IDs.
Walkthrough: scenario setup, business objective, user actions, outcome, alternate path, reset. Developer view explains rules and gaps; tester view shows test data and expectations.
Release: Git diff, feature preservation, browser functional tests, responsive design, accessibility, no console errors, no sensitive data, doc sync, known limitations and rollback commit. Target 100% approved features accounted for and 100% critical tests passing; report measured counts, not invented metrics.
