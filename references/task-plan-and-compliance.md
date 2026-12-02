# Task plan, orchestration and workflow compliance

## When a task plan is mandatory

Create a task plan before implementation when work spans multiple screens, changes shared tokens/components, affects permissions or business rules, imports a substantial existing app, changes financial calculations, or includes a release/deployment.

For a small isolated copy or spacing change, use a lightweight plan and proceed within the stated scope.

## Task plan fields

- task ID, objective and requested outcome;
- source/repository and baseline commit/snapshot;
- scope and explicit non-goals;
- impacted and unaffected requirements, screens, features and components;
- domain/role dependencies;
- tasks, sequence, owner/role and dependencies;
- risks and rollback plan;
- acceptance criteria and test IDs;
- approval checkpoints;
- status: proposed / approved / in progress / blocked / complete.

## Orchestration rules

- The master orchestrator owns routing and final conflict resolution.
- Specialists have bounded responsibilities and return structured outputs.
- Do not pretend specialist roles are independent agents unless the environment actually provides that capability.
- Use parallel read-only review agents only when available and when independent review adds value.
- If specialists disagree, resolve in this order: safety/security/privacy/legal; business correctness and mandatory controls; accessibility and primary task completion; truthful content; approved product and design constraints; maintainability; visual novelty.
- Ask for a decision when a genuine business trade-off cannot be resolved from evidence.

## Workflow compliance supervisor

Compare each promised journey and deliverable against actual files, screens, code, tests and reports. For every item record:
- expected artifact or behavior;
- actual location/selector/test ID;
- status: Ran / Skipped / Planned / Manual / Blocked;
- evidence;
- owner/next action.

A plan is not implementation. A test case is not an executed test. A screenshot is not proof of behavior. A static lint result is not proof of usability. A generated document is not stakeholder approval.

## Change-control gate

Before modifying a shared component or design token, list all consumers. Before removing or changing a feature, identify exact stable IDs and obtain explicit approval. Preserve the prior baseline and regression tests outside candidate edits. If a task is interrupted, report exact completed work and next safe step; do not claim background work continues after the session ends.
