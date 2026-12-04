# Aurelia Studio — executable e-commerce showcase

A fictional ready-to-ship jewellery store. Follow the [flagship story](../../README.md), then reproduce it here. All products, prices, estimates, decisions and credentials are synthetic. No actual merchant, customer, payment, legal compliance or production readiness is claimed.

## What is implemented

- Customer catalogue, category and text filters, product detail, stock-aware cart, synthetic delivery reference, simulated success/failure, order history.
- Staff inventory and order queue, Confirmed → Packed → Shipped → Delivered → simulated Refunded (no restocking or actual refund).
- Light, Dark and Black & White themes, responsive layouts, original CSS artwork, demo reset. Role switch in mock only.
- Limited actual HTTP/SQLite reference: authenticated synthetic customer/staff, server-side permissions, authoritative integer totals, transactionally decremented stock, successful attempt-key replay and transactional order history.
- Seven canonical requirements, seven screens, seven feature-linked tests, seven component contracts, planning inputs and commercial assumptions. Canonical decisions remain proposed.
- Actual quality dashboard, selected offline parity and integration/browser tests, screenshots and separate results.

The mock is not a production store. The backend simulates payments and consumes inventory on successful demo checkout; it does not implement asynchronous payment reservation/expiry, signed provider events, tax, shipping, real addresses, real returns, partial refunds, independent refund role, catalogue editor, production identity, TLS, tenancy or deployment. A local Basic-auth example is not a production template.

## Reproduce the complete showcase

From ProductHero root, use a fresh output directory:

```bash
cd ui-kit
npm install # use npm ci if a reviewed lockfile exists
cd ..
python -m pip install -r starter/requirements-dev.txt -r requirements-artifacts.txt
python -m playwright install chromium
python examples/aurelia-studio/build_showcase.py /tmp/aurelia-showcase
```

Platform browser prerequisites may also be required. Open /tmp/aurelia-showcase/mock/standalone.html for the offline mock and /tmp/aurelia-showcase/quality-dashboard.html for execution evidence. Use the modular directory for local HTTP or the actual backend. No build output is falsely pre-labelled as passed.

Output includes docs/ (manifest, product JSON, brief/PRD/SRS, workflows, tests/RTM, design preview/tokens, planning JSON/Gantt, implementation prompt), office/ (optional native exports), mock/ (standalone and modular build plus parity report), screenshots/, commercial-report.json, quality-results.json, quality-dashboard.html and delivery.zip. The ZIP retains the generated output paths, screenshots, source files and hash inventory; use the extracted quality-dashboard.html to navigate. The source subfolder is a reference snapshot; rebuild with the full ProductHero checkout. GitHub Actions publishes the full synthetic CI output for reproducibility subject to retention, not automatic public hosting.

## Run the actual local application

```bash
python examples/aurelia-studio/backend.py --site /tmp/aurelia-showcase/mock/modular --db /tmp/aurelia-local.sqlite --port 8766
```

Open http://127.0.0.1:8766. Use the random local credentials printed by the server and separate browser contexts for customer and staff. Never expose it to the network. Do not enter real addresses or payment information.

Run the API suite separately:

```bash
cd examples/aurelia-studio
python -m unittest -v test_backend.py
```

## Source and evidence

[Discovery](discovery.md) · [Canonical definition](product.json) · [Commercial inputs](commercial-input.json) · [Mock source](mock/index.html) · [Parity cases](mock-parity.json) · [Backend](backend.py) · [API tests](test_backend.py) · [Browser test](browser_test.py) · [Build runner](build_showcase.py) · [Store-specific implementation prompt](implementation-prompt.md)

Actual results belong to the generated dashboard and specific CI run. Structural artifact mapping, synthetic lab tests and native Office readback do not certify production behavior. The release and operations questions in the README remain separate acceptance gates.
