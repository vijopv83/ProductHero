# Domain component templates

Reusable starting points; use approved domain semantics and synthetic data. Copy the relevant source from the linked registered component or executable example, not the whole application. Do not claim production business logic. Review design, roles, states, keyboard and tests.

| Domain | Component pattern | Reuse source | Verify |
|---|---|---|---|
| Common | Queue, validated form, dialog, feedback | PH-104–107 | Filters, errors, focus, state |
| BFSI | Maker-checker approval and evidence/ATR | PH-108–109 | Independent permissions, severity, review and closure |
| Fund administration | Capital call and reconciliation | PH-110–111, EL-105 | Approved rounding, allocation, totals and exceptions |
| Vision AI | Camera health, incident review | PH-112–113 | Simulated event states, evidence and false-positive handling |
| E-commerce | Product card, stock-aware cart, order workbench | [Aurelia source](../../examples/aurelia-studio/mock/assets/app.js) and [markup patterns](commerce.html) | Stock, quantity, totals, simulated outcome, fulfilment |
| Enterprise | Shell, grid, forms, choice, exact values | EL-101–105 | Actual API contracts and negative cases |

Original [component registry](../../ui-kit/components.json), [enterprise registry](../../ui-kit/enterprise-components.json), [reuse guide](../../ui-kit/README.md). Existing reusable components retain their IDs and source. Commerce markup is inert until wired to product-specific state; never present dead controls as complete.
