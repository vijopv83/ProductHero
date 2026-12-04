# Output contract — audience artifacts

The core build deliverable is runnable static HTML per [module 04](../modules/04-build-html.md). [Module 06](../modules/06-deliver.md) owns delivery. Select the following supporting artifacts by scope; do not make every document a prerequisite to HTML work. For a small change update only impacted records.

Canonical records: IDs REQ-, BR-, WF-, UI-, F-, TC-, DEC-, CR-, RISK-; keep IDs stable and cross-reference. The starter `spec/project.json` is the example source for generated Markdown and CSV. For real projects extend it with approved details, source references, assumptions, actors, field dictionary, NFRs, roles, workflows, risks, milestones and scenarios. Project artifacts remain private; publish only reviewed synthetic `site/`.

| Audience | Deliverables |
|---|---|
| Client | Product brief, business workflow diagrams, interactive prototype, guided scenarios with reset, UAT and open decisions |
| Developer | BRD, PRD, SRS, business rules, state transitions, permission matrix, field dictionary, integration contracts, NFRs, design spec, backlog, acceptance criteria |
| Tester | Test strategy, manual cases with fixtures/steps/expected outcomes, negative/boundary/role cases, RTM, executable regression suite and actual results |
| Manager | Scope, roadmap, milestone/dependency plan, RAID, decision log, evidence ledger, release readiness and change impact |
| Commercial / leadership | Problem brief, customer discovery evidence, competitor matrix, TAM/SAM/SOM assumptions, pricing and packaging hypotheses, unit economics, customer ROI, viability decision and experiment plan |
| Training | Task-by-task walkthrough, expected state, explanations and recovery |

Default deliverables: versioned Markdown and CSV (spreadsheet import), Mermaid diagrams, static HTML, Playwright test source. If requested and tools exist, export real DOCX, PDF, XLSX or PPTX; verify generated documents and link only actual files. Do not describe CSV as native XLSX or Markdown as PDF. Generate docs on each approved change; verify references and review prose for drift. Include a version/commit and release notes; mark examples and proposals as such. Do not put internal docs or test data in public Pages output.

Design deliverables for new projects or material redesigns:
- `design-system/MASTER.md` with product-aware pattern/style decisions and rationale.
- `design-system/tokens.json` as the editable token source; generated `tokens.css` and a theme preview.
- `design-system/components.md` with component anatomy, variants, states and accessibility contracts.
- `design-system/pages/*.md` only for justified page-specific overrides.
- `design-system/decisions.md` with evidence, rejected alternatives, approvals and change history.
- Design review report covering all three themes, viewports, accessibility, feature preservation and visual comparisons.

Optional brand and presentation deliverables (only when requested or justified by the project): brand guidelines and messaging, logo brief/asset register, SVG icon set, corporate identity mockups, client pitch or product walkthrough deck, HTML slide presentation, and marketing banners/social assets. Do not create marketing assets as a default prerequisite for building an application prototype.


Commercial deliverables for new products or major investment decisions:
- `commercial/problem-brief.md` and `customer-discovery-plan.md`.
- `commercial/evidence-register.csv` and `assumptions-log.csv`.
- `commercial/competitor-matrix.csv` and `market-sizing.md`.
- `commercial/pricing-analysis.md` and `pricing-experiment.md`.
- `commercial/business-case.md`, unit-economics and ROI calculation outputs.
- Viability scorecard, MVP prioritization and a decision/experiment log.
- Include formulas, source dates, geography, unit definitions, evidence confidence, exclusions and sensitivity ranges. Mark example values as illustrative.

For the optional versioned artifact engine and native exports, see [artifact management](artifact-management.md). Include the [actual-application implementation prompt](../templates/artifacts/build-actual-application.md) for developer/QA/complete handoff when selected. ProductHero remains a prototype skill by default; the actual engineering implementation occurs in an authorized repository and stack with appropriate approvals.

Project Management mode and Complete Product Package additionally support [project planning](project-planning.md): WBS, role capacity, estimates, dependency-only CPM, resource-levelled working-day forecast, cost, milestones, RAID/RACI, sprint capacity, baseline comparison, HTML Gantt and spreadsheet sheets from explicit planning inputs. Forecasts do not establish delivery commitments.

Canonical [design artifact delivery](design-artifacts.md) supports selected client-demo, MVP, developer and complete modes. For actual application engineering see [opt-in workflow](actual-application-engineering.md) and the limited synthetic reference, not a production-ready template.
