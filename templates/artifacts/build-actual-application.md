# Build the actual application

Use this prompt in Codex or an authorized coding agent in the actual product repository, after the prototype and requirements have been reviewed.

```text
Use the provided ProductHero product.json, approved BRD/PRD/SRS, business rules,
role-permission matrix, workflow diagrams, field dictionary, integration
contracts, test cases, traceability and interactive prototype as the
implementation baseline.

Build the actual application — not another static prototype.

Inspect the existing repository, architecture, stack, approved requirements,
tests and deployment constraints. Preserve approved functionality. Identify
proposed rules, open decisions and missing requirements before coding.
Confirm material architectural, security, privacy, permission and financial
decisions with me; do not invent them.

Implement real frontend and backend, database schema and migrations,
authentication, server-side authorization and tenant isolation where applicable,
validated APIs, business transactions, audit trail, error recovery and approved
integration boundaries. Replace synthetic behavior with real implementation.
Reuse approved design and components; never reuse mock role switching as security.

Implement vertical slices with stable requirement/feature/test IDs. Run unit,
integration, E2E, negative authorization, boundary, concurrency and regression
tests as applicable. Verify actual NFRs; report real evidence and gaps.

Maintain the canonical product definition, regenerate affected artifacts and
keep implementation, API contracts, tests and traceability synchronized.
Deliver runnable source, configuration examples without secrets, migrations,
setup/test commands, deployment and rollback plan, actual test evidence and
a release-readiness assessment.

Do not deploy or publish, use production credentials, or claim compliance
or production readiness without separate authorization and appropriate review.
```

The generated implementation.md contains the product name, version, scope and open decisions. This is an engineering handoff; ProductHero's default build remains a static prototype.
