# Actual application engineering workflow (opt-in)

Default ProductHero output stays static HTML. On explicit actual-application request use the approved canonical definition, prototype, design artifacts, implementation prompt and planning baseline. Inspect the target repo and approved stack first. Require approval for technology changes, security boundaries, data, material business rules and external integrations. No production credentials or deployment.

| Gate | Work | Evidence |
|---|---|---|
| E0 | Approved scope, architecture decisions, data classification, threat model | reviewed records, unresolved questions |
| E1 | Data schema/migrations, API contracts, domain and authorization rules | versioned source, migration/recovery tests |
| E2 | Vertical slices: real UI, services, transactions, persistence and audit events | unit, API, integration, negative authorization |
| E3 | Integrations, failure/retry, accessibility, performance and security | environment-specific actual evidence, no mock substitutions |
| E4 | Operational readiness: monitoring, secrets, backups, recovery, CI/CD and rollback | approved procedures and actual readiness tests |
| E5 | Independent acceptance and explicitly authorized deployment | scoped signoff; no inferred approval |

Use the [implementation prompt](../templates/artifacts/build-actual-application.md). Keep requirement IDs and tests linked to real implementation; do not copy static mock permissions or localStorage as security. Stop if material decisions or actual tools are missing. Record risk, assumptions, decisions, changes and evidence. Avoid automatic code generation for unapproved business rules.

[Local reference project](../examples/review-journey/README.md) demonstrates a limited real application using Python HTTP, SQLite, server authentication/authorization and actual tests. It is synthetic and not production-ready: localhost only, simple Basic authentication, no TLS, identity provider, tenant isolation, operational controls, full resubmission or integration coverage. Use it to understand the transition, not as a production template. Additional technology stacks and independent acceptance remain open.
