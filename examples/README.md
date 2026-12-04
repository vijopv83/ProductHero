# ProductHero example library

**Flagship:** [Aurelia Studio](aurelia-studio/README.md) — executable synthetic e-commerce storefront and staff workbench, artifact generation, local backend and test runner. Production commerce remains out of scope.

Start with the [complete reference journey](review-journey/README.md), a runnable synthetic example; other domain exercises below are suggested prompts, not completed applications. All 135 capability contracts have a [cookbook exercise](capability-cookbook.md). Use synthetic data and review actual rules.

| Scenario | Copyable prompt fragment | Expected artifacts |
|---|---|---|
| Gold loan audit | Model stock verification separately from purity assessment; define custody, reviewer, evidence and remediation | Approved workflows, HTML, test and RTM; no real gold or client data |
| Private equity | Model commitments and capital calls using explicitly approved allocation, catch-up and rounding rules | Calculation fixture, exception tests, reconciliation |
| CRM | Design a lead qualification and conversion workbench with role permissions and reports | Screens, synthetic pipeline, workflow tests |
| Jewellery storefront | Create premium responsive catalogue and product details from approved brand and licensed imagery | Design system, static interactive prototype, accessibility review |
| HRMS | Model employee onboarding and leave requests with approved roles and exceptions | Workflows, forms, approvals, tests |
| Vision AI | Design a simulated incident review queue; label detections as mock and define evidence and false-alarm handling | Workbench, exception scenarios, no real inference claim |
| Project management | Use the explicit estimates and calendars in the synthetic product example; compute CPM and resource schedule | Planning JSON, Gantt, CSV/XLSX, release impact |
| Commercial research | Research real competitors with dated sources and separately label hypotheses; use supplied assumptions in ROI calculator | Evidence register, market sizing, unit economics and sensitivity |
| Actual application | Follow the reference journey; build only authorized vertical slices | Local real HTTP, persistence, authorization, integration and browser tests |

## Permanent public examples

Source links: [UI kit](../ui-kit/README.md), [design starter](../starter/design-system/), [canonical example](../templates/artifacts/product.example.json), [commercial calculator examples](../commercial/examples/), [font profiles](font-profiles.md). To produce downloadable samples locally follow each guide. Prior verified sample artifacts (GitHub Actions retention applies): [standalone HTML](https://github.com/vijopv83/ProductHero/actions/runs/47444561915/artifacts/15899790757), [planning and Office exports](https://github.com/vijopv83/ProductHero/actions/runs/47444561915/artifacts/15899207317), [quality benchmark](https://github.com/vijopv83/ProductHero/actions/runs/47444561915/artifacts/15899810752). No public hosting or release publication implied.

## Search the complete cookbook offline

From the skill root run `python scripts/capability_cookbook.py --out /tmp/producthero-cookbook.html` (new output path). The generator checks registry, mapping, source paths and prompt coverage. Open the resulting HTML and search by capability, domain or task. This verifies documentation structure, not agent performance.
