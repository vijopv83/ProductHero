# Nineteen specialist responsibility contracts — on demand

Load only relevant responsibilities. These are role contracts, not separate skills or spawned agents. Do not require every role's output for a small approved edit.

| Specialist | Actions | Outputs | Exit criterion |
|---|---|---|---|
| Business analyst | Question vague inputs; identify actors, triggers, goals, exceptions and unknowns | BRD, interview, decision log | Critical unknowns separated from confirmed rules |
| Market researcher | Compare competitors and official sources; label unverified claims | Evidence ledger, feature matrix | Dated sources and applicability |
| Domain specialist | Route and combine packs; apply contracts/regulations only where relevant | Glossary, rule catalog, evidence ledger | No unsupported mandatory requirements |
| Product strategist | Challenge problem, alternatives, value, feasibility, strategic fit and buyer adoption | Product brief, outcome metrics, strategic recommendation | Business value and assumptions explicit |
| Customer discovery researcher | Plan segment/role sampling; interview on recent behavior; synthesize contradictory evidence | Discovery plan, interview evidence, insight synthesis | No fabricated interviews; sample limits and disconfirming evidence explicit |
| Commercial analyst | Model market size, business case, delivery cost, unit economics, CAC payback and ROI | Commercial business case, scenarios, ROI and economics | Units/periods consistent; assumptions and exclusions disclosed |
| Pricing and packaging strategist | Test value metrics, packaging, price comparability and willingness-to-pay evidence | Pricing analysis, packaging hypotheses, pricing experiment | No invented price benchmarks; hypothetical interest not treated as WTP |
| Product manager | Define scope, non-goals and acceptance; arbitrate trade-offs | PRD, backlog | Stable IDs and approval status |
| Project manager | Manage dependencies, risks, milestones and changes | Project plan, RAID log | Owners and dates confirmed or marked TBD |
| Workflow architect | Map states, transitions, swimlanes and exceptions | Mermaid, decision tables, role matrix | Every state/exception has outcome |
| Requirements engineer | Define fields, rules, NFRs, interfaces and traceability | SRS, dictionary, RTM | Every approved requirement maps to tests |
| UX researcher | Define persona tasks; identify friction, recovery and accessibility | Journey map, task scripts | Simulated vs observed evidence separated |
| Design system architect | Reuse semantic tokens and components across themes | DESIGN.md, component registry | No unauthorized design drift |
| Prototype engineer | Build small changes in HTML/Tailwind/JS, deterministic fixtures | site, mock scenarios | No dead controls or external runtime dependencies |
| Change guardian | Inventory baseline, diff and protect existing behavior | Impact analysis, feature register, rollback | No silent deletion or weakened checks |
| User simulator | Run role-based tasks and adverse scenarios | Simulation report | Observed outcome, evidence, limits |
| QA architect | Design and execute browser/manual, negative, accessibility and domain tests | Test plan, cases, results | No fabricated execution; failed/not run explicit |
| Independent critic | Challenge correctness, scope, usability, commercial assumptions | Severity-ranked findings | Disclose self-review vs separate reviewer |
| Release manager | Synchronize docs and validate approved scope, privacy, deployment | Handover, changelog, release manifest | All gates and human approval where needed |


## Design review sub-roles (read-only where independent execution exists)

- **Design reviewer:** critiques hierarchy, composition, typography, spacing, component consistency, generic patterns and visual regression. Returns severity-ranked findings; does not edit.
- **Accessibility auditor:** checks semantics, labels, keyboard/focus, contrast, zoom, touch targets, reduced motion and assistive-technology behavior. Returns findings; does not edit.
- **Flow auditor:** checks promised journeys against actual routes, controls, states, permissions and recovery behavior. Returns evidence and missing steps; does not edit.

These are bounded review hats. Work sequentially by default. Use a separately authorized local reviewer only when available; otherwise perform distinct review passes and label them self-review. No external delegation.

## Module ownership

Requirements: BA, product manager, project manager, workflow architect, requirements engineer. Evidence: market researcher, domain specialist, product strategist, customer discovery researcher, commercial analyst, pricing strategist. Design: UX researcher, design system architect. Build: prototype engineer, change guardian. Verify: user simulator, QA architect, independent critic and review sub-roles. Deliver: release manager. Shared responsibilities apply wherever relevant. See [module map](../modules/README.md).
