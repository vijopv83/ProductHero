# Commercial Intelligence Operating Method

## 1. Separate five questions

1. **Problem validity:** Is a real, recurring, costly problem experienced by an identifiable segment?
2. **Demand validity:** Is there behavioral evidence that the segment is actively seeking a solution or allocating resources?
3. **Solution viability:** Can the product solve the problem with acceptable technical, operational, regulatory and delivery risk?
4. **Commercial viability:** Can the business capture enough value to support acquisition, implementation, service, support and ongoing development?
5. **Strategic fit:** Does the opportunity fit the organisation's capabilities, distribution, risk appetite and portfolio?

Do not collapse these into one vague statement that an idea is "good".

## 2. Stage gates

### Gate 0 — Problem brief
- Target segment and context are specific.
- User, buyer, economic buyer and approver are distinguished.
- Current workflow and workaround are documented.
- Frequency, severity and consequences have evidence or are explicitly unknown.
- Success outcome has a measurable definition.

### Gate 1 — Customer discovery
- Interviewees match the target segment and role.
- Questions investigate recent real behavior, not hypothetical enthusiasm.
- Current workaround, spending, internal effort, decision path and urgency are captured.
- Verbatim quotes are used only with permission and accurate attribution.
- Evidence is segmented; a few anecdotes are not presented as market proof.

### Gate 2 — Market and alternatives
- Direct competitors, indirect alternatives, internal build, manual workaround and doing nothing are considered.
- Competitor claims are sourced and date-stamped.
- Public list prices, observed transaction prices, quote-only pricing and assumptions are separated.
- TAM/SAM/SOM is bottom-up where possible and assumptions are visible.

### Gate 3 — Value and monetisation
- Value proposition is tied to a measurable customer outcome.
- Buyer and procurement path are known or flagged as unknown.
- Pricing metric aligns with delivered value and customer budget logic.
- Packaging boundaries and implementation/support charges are considered.
- Willingness to pay is supported by behavioral evidence, paid pilots, procurement activity or actual contracts—not compliments.

### Gate 4 — Economics and feasibility
- Direct delivery, hosting/compute, third-party, implementation, support, sales and maintenance costs are included. CAC includes the fully loaded acquisition effort (sales and marketing costs attributable to acquired customers), not just ad spend.
- Contribution margin, gross margin, CAC payback and break-even are calculated where inputs exist.
- Low/base/high scenarios are modelled for uncertain inputs.
- Customer ROI excludes unmonetised productivity and gross revenue from cash benefits.
- Regulatory, privacy, security, integration and operational blockers are assessed.

### Gate 5 — Decision
Choose one:
- **Proceed to scoped validation/POC:** core evidence exists, with bounded unknowns.
- **Validate further:** important assumptions remain untested.
- **Pivot:** problem is credible but segment, workflow, value metric or solution needs change.
- **Stop:** evidence indicates insufficient demand, unacceptable risk or untenable economics.

State what evidence would change the decision, owner, due date and cost of the next experiment.

## 3. Evidence hierarchy

Prefer, in order (context matters):
1. Signed contract, paid deployment, renewal, purchase order or actual budget allocation.
2. Observed customer workflow, usage, transaction or operational data.
3. Documented procurement, security review, RFP or pilot commitment.
4. Structured interview about recent actual behavior with role and context.
5. Credible public market data and primary product/pricing documentation.
6. Expert opinion or secondary research.
7. Hypothesis, internal estimate or AI inference.

Do not treat this as a universal statistical ranking. A source is useful only for the claim it can support.

## 4. Market sizing

Use transparent bottom-up estimates:
- TAM: total relevant organisations / eligible units × realistic annual spend per unit.
- SAM: portion reachable given geography, institution type, regulation, integrations and product scope.
- SOM: realistically obtainable share over a defined horizon, constrained by sales capacity, implementation capacity, procurement cycles and competition.

Show count sources, price assumptions, date, geography and ranges. Avoid unsupported market-share percentages and double counting.

## 5. Pricing research

Compare equivalent scope, units, term, support, implementation, integrations, usage limits, taxes and contract conditions. Do not compare a per-camera subscription with a full managed-service quote as if they were equivalent.

Explore pricing metrics such as institution, branch, fund, investor, active account, transaction, camera/feed, site, user, AUM/AUA or usage—but select only when aligned to value, predictability, buyer budget and delivery cost. Do not invent market prices.

## 6. MVP rules

- Mandatory legal, regulatory, security, safety, audit, data integrity and core-control requirements are non-negotiable. If mandatory status is uncertain, protect the control provisionally until the accountable legal/compliance/security owner confirms applicability.
- Rank discretionary features by evidence, customer value, reach, confidence, effort, dependencies and risk. For a RICE-style calculation, define one consistent reach period; use a documented impact scale (for example 0.25 / 0.5 / 1 / 2 / 3), confidence from 0 to 1 and effort in person-weeks. Do not compare scores built with different scales or periods.
- Separate demo-only simulation from production behavior.
- Prefer the smallest end-to-end workflow that can validate the riskiest assumption.

## 7. Domain lenses

### BFSI
Map institution type, regulator/jurisdiction, buyer committee, core banking/LOS/LMS integrations, branch operations, auditability, data residency/privacy, security review, procurement and change management. Potential pricing metrics include institution, branch, active account, transaction, module or user. Measure actual operating cost, turnaround time, error rate, loss exposure and adoption. Never claim regulatory compliance from a prototype.

### Private Equity / VC
Map fund structure, GP/LP roles, fund administrator, fund accounting, investor count, fund count, closings, capital calls, distributions, waterfalls, equalisation, reporting and LPA dependencies. Potential pricing metrics include fund, investor, transaction, asset/fund complexity or service tier. Validate against fund documents and operating models.

### Hedge Funds
Map manager, fund administrator, prime broker, custodian, transfer agent, investor, strategy, fund/share class, AUM, NAV frequency, instruments, valuation, reconciliation, subscriptions/redemptions, fees and liquidity terms. Pricing must account for frequency, complexity, integrations and operational risk. Do not assume all funds use the same valuation or fee rules.

### Vision AI
Map buyer, site/branch, cameras/feeds, NVR, RTSP/ONVIF, network, storage, compute, model inference, alert review, false positives, missed detections, retention, privacy, installation, support and SLA. TCO must include hardware, compute, storage, bandwidth, installation, maintenance and human review. AI accuracy claims require measured field evidence and defined datasets/conditions.

### Other domains
Create a domain brief before applying specialist assumptions. Do not force a BFSI, fund or Vision AI pricing model onto an unrelated product.

## 8. Commercial review output

Every commercial review should include:
- Executive recommendation and confidence.
- Problem and target segment.
- Buyer/user/approver map.
- Evidence and unknowns.
- Competitor/substitute matrix.
- Market sizing assumptions.
- Value proposition and measurable outcomes.
- Pricing/packaging hypotheses.
- Unit economics and sensitivity.
- Customer ROI model where relevant.
- MVP scope and mandatory controls.
- Top risks and kill criteria.
- Next experiments, owners, dates and cost.
