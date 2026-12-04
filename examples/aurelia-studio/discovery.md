# Aurelia Studio — discovery and scope decisions

This fictional jewellery retailer is ProductHero's e-commerce teaching example. All records are proposed synthetic decisions, not approval from an actual business.

| Clarification | Example decision | Follow-up |
|---|---|---|
| What is sold? | Four fixed-price ready-to-ship fictional SKUs | Actual material, certification and claims need merchant evidence |
| How is stock managed? | Per-SKU units; immediate atomic simulated successful checkout | Real reservation expiration, payment-late success unresolved |
| Who buys? | Mock customer; authenticated synthetic local identity for real reference | Guest/account, privacy and retention unresolved |
| What is payment? | Explicit simulated success/failure, no real funds | Gateway, signed callbacks and sandbox acceptance unresolved |
| Staff responsibilities? | One simplified staff role for fulfilment and demo refund | Production segregation, approvals and return policy unresolved |
| What is delivery? | Synthetic delivery reference, no address persistence | Shipping and taxation rules unresolved |
| Brand? | System fonts and original CSS illustrations, warm ivory/charcoal/brown | Real brand, photography and rights require approval |
| Launch? | Local lab only | Production environment, security, operations, release approvals open |

Workflow: Catalogue → Detail → Cart → Simulated checkout → Confirmed → Packed → Shipped → Delivered → optional simulated Refunded. No real stock reservation, payment settlement, shipping or money movement.

Use [product.json](product.json) as the canonical input. It is linked to test definitions TC-001–TC-007. The sample planning estimates and commercial assumptions are fictional, not a quotation. Scope and test evidence must be kept distinct. Actual implementation is deliberately limited to local SQLite and authenticated synthetic accounts.
