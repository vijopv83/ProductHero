# Aurelia Studio — actual application engineering prompt

Use product.json, discovery.md, generated design contracts, plan, RTM, mock and actual lab evidence. This is a synthetic reference, not an approved production store. Work only in the authorized application repository.

First confirm the actual commerce architecture (hosted platform or custom), data model, merchant policies, identity, tax, shipping, payment-provider and security requirements. Ask adaptive follow-ups and record decisions. Do not convert this prototype into a real payment system simply by changing the simulated outcome selector.

Implement approved vertical slices:
- REQ-001 / F-001: catalogue and search; REQ-002 / F-002: SKU, pricing and stock.
- REQ-003 / F-003: authoritative cart totals in integer minor units; define taxes, discounts and shipping with the owner.
- REQ-004 / F-004: inventory reservation lifecycle, transactional checkout and contention; specify expiry/late events.
- REQ-005 / F-005: approved sandbox provider, verified callbacks, idempotency and reconciliation. Never handle real card data in the mock.
- REQ-006 / F-006: fulfilment, record-level permissions and auditable transitions.
- REQ-007 / F-007: reviewed returns/refunds, separate roles and provider reconciliation; no assumptions about restock or partial refunds.

Reuse approved design, maintain IDs and add unit, integration, E2E, concurrent checkout, payment replay/recovery, negative authorization, accessibility, performance and operational checks. Report actual test evidence separately from authored definitions. Retain proposed and unresolved decisions; obtain architecture and launch approval. Deliver runnable source, data migrations, API contracts, test reports, deployment/rollback and maintenance plan. No live payments, production credentials, publication or deployment without separate approval.

The limited localhost reference implements only immediate simulated successful checkout, fixed catalogue, local Basic auth and staff state changes. It does not certify real payment, reservation expiry, tax, shipping, identity, segregation or production acceptance.
