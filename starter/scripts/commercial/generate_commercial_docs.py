#!/usr/bin/env python3
"""Generate commercial Markdown artefacts from one structured JSON register."""
from __future__ import annotations
import argparse, json
from pathlib import Path


def text(value):
    if value is None or value == "" or value == []:
        return "Not yet established"
    if isinstance(value, list):
        return "\n".join(f"- {item}" for item in value) if value else "Not yet established"
    if isinstance(value, dict):
        return "\n".join(f"- **{k}:** {v}" for k, v in value.items())
    return str(value)


def bullets(values):
    return text(values)


def render(data):
    name = text(data.get("project_name"))
    version = text(data.get("version"))
    problem = data.get("problem", {})
    market = data.get("market", {})
    discovery = data.get("customer_discovery", {})
    pricing = data.get("pricing", {})
    economics = data.get("economics", {})
    roi = data.get("customer_roi", {})
    viability = data.get("viability", {})
    mvp = data.get("mvp", {})
    decision = data.get("next_decision", {})
    risks = data.get("risks", [])
    meta = f"**Project:** {name}  \n**Version:** {version}  \n**Domain:** {text(data.get('domain'))}  \n**Jurisdiction:** {text(data.get('jurisdiction'))}  \n**Decision status:** {text(data.get('decision_status'))}\n"
    problem_doc = f"""# Problem Brief — {name}\n\n{meta}\n## Target segment and buying group\n- Target segment: {text(problem.get('target_segment'))}\n- Primary user: {text(problem.get('primary_user'))}\n- Champion: {text(problem.get('champion'))}\n- Economic buyer: {text(problem.get('economic_buyer'))}\n- Approver: {text(problem.get('approver'))}\n- Budget source: {text(problem.get('budget_source'))}\n- Procurement path: {text(problem.get('procurement_path'))}\n- Security / compliance approvals: {bullets(problem.get('security_or_compliance_approvals'))}\n- Switching barriers: {bullets(problem.get('switching_barriers'))}\n\n## Problem\n{text(problem.get('problem_statement'))}\n\n## Current state and impact\n- Current workaround: {text(problem.get('current_workaround'))}\n- Frequency: {text(problem.get('frequency'))}\n- Severity / impact: {text(problem.get('severity_or_impact'))}\n\n## Desired outcome\n- Success outcome: {text(problem.get('success_outcome'))}\n- Baseline metric: {text(problem.get('baseline_metric'))}\n- Target metric: {text(problem.get('target_metric'))}\n\n## Customer discovery evidence\n- Target roles: {bullets(discovery.get('target_roles'))}\n- Interviews completed: {text(discovery.get('interviews_completed'))}\n- Observed patterns: {bullets(discovery.get('observed_patterns'))}\n- Contradictory evidence: {bullets(discovery.get('contradictory_evidence'))}\n- Unknowns: {bullets(discovery.get('unknowns'))}\n\n## Next experiment\n- Experiment: {text(decision.get('next_experiment'))}\n- Owner: {text(decision.get('owner'))}\n- Due date: {text(decision.get('due_date'))}\n- Success criteria: {text(decision.get('success_criteria'))}\n"""
    market_doc = f"""# Market Sizing and Alternatives — {name}\n\n{meta}\n## Geography and period\n- Geography: {text(market.get('geography'))}\n- Period: {text(market.get('period'))}\n\n## TAM\n- Method: {text(market.get('tam_method'))}\n- Estimate range: {text(market.get('tam_range'))}\n- Assumptions: {bullets(market.get('tam_assumptions'))}\n\n## SAM\n- Method: {text(market.get('sam_method'))}\n- Estimate range: {text(market.get('sam_range'))}\n- Assumptions: {bullets(market.get('sam_assumptions'))}\n\n## SOM\n- Method: {text(market.get('som_method'))}\n- Estimate range: {text(market.get('som_range'))}\n- Assumptions: {bullets(market.get('som_assumptions'))}\n\n## Alternatives\n{bullets(market.get('alternatives'))}\n\n> No market size or share is inferred from missing inputs. Add source IDs, source dates, units, ranges and capacity constraints before using this analysis for a decision.\n"""
    pricing_doc = f"""# Pricing and Packaging Analysis — {name}\n\n{meta}\n## Value metric hypothesis\n{text(pricing.get('value_metric_hypothesis'))}\n- Implementation fee hypothesis: {text(pricing.get('implementation_fee_hypothesis'))}\n- Recurring price hypothesis: {text(pricing.get('recurring_price_hypothesis'))}\n- Price scope: {text(pricing.get('price_scope'))}\n\n## Packaging hypotheses\n{bullets(pricing.get('packaging_hypotheses'))}\n\n## Pricing evidence\n{bullets(pricing.get('pricing_evidence'))}\n\n## Willingness-to-pay evidence\n{bullets(pricing.get('willingness_to_pay_evidence'))}\n\n> Distinguish public list prices, quote-only pricing, observed contract prices and internal hypotheses. Stated interest alone is not willingness-to-pay evidence.\n"""
    economics_doc = f"""# Commercial Business Case — {name}\n\n{meta}\n## Problem and value\n- Problem: {text(problem.get('problem_statement'))}\n- Segment: {text(problem.get('target_segment'))}\n- Success outcome: {text(problem.get('success_outcome'))}\n\n## Market\n- TAM method / range: {text(market.get('tam_method'))} / {text(market.get('tam_range'))}\n- SAM method / range: {text(market.get('sam_method'))} / {text(market.get('sam_range'))}\n- SOM method / range: {text(market.get('som_method'))} / {text(market.get('som_range'))}\n\n## Unit economics assumptions ({text(economics.get('currency'))})\n- Monthly revenue per customer: {text(economics.get('monthly_revenue_per_customer'))}\n- Monthly variable cost per customer: {text(economics.get('monthly_variable_cost_per_customer'))}\n- Monthly fixed cost: {text(economics.get('monthly_fixed_cost'))}\n- Customer acquisition cost: {text(economics.get('customer_acquisition_cost'))}\n- Monthly logo churn: {text(economics.get('monthly_logo_churn_rate'))}\n- Cost components: {bullets(economics.get('cost_components'))}\n- Exclusions: {bullets(economics.get('cost_exclusions'))}\n\n## Customer ROI assumptions ({text(economics.get('currency'))})\n- Implementation cost: {text(roi.get('implementation_cost'))}\n- Annual recurring cost: {text(roi.get('annual_recurring_cost'))}\n- Annual cash savings: {text(roi.get('annual_cash_savings'))}\n- Incremental contribution profit: {text(roi.get('annual_incremental_contribution_profit'))}\n- Expected loss reduction: {text(roi.get('annual_expected_loss_reduction'))}\n- Monetized capacity value: {text(roi.get('annual_monetized_capacity_value'))}\n- Evidence / exclusions: {bullets(roi.get('roi_evidence_and_exclusions'))}\n\n## Viability assessment\n- Recommendation: {text(viability.get('recommendation'))}\n- Evidence coverage: {text(viability.get('evidence_coverage_pct'))}\n- Critical gates: {text(viability.get('critical_gates'))}\n- Rationale: {text(viability.get('decision_rationale'))}\n\n## MVP boundaries\n- Mandatory controls: {bullets(mvp.get('mandatory_controls'))}\n- Discretionary features: {bullets(mvp.get('discretionary_features'))}\n- Non-goals: {bullets(mvp.get('non_goals'))}\n- Experiments: {bullets(mvp.get('experiments'))}\n\n## Risks\n{bullets(risks)}\n\n## Decision and next action\n- Decision owner: {text(decision.get('decision_owner'))}\n- Next experiment: {text(decision.get('next_experiment'))}\n- Owner / due date: {text(decision.get('owner'))} / {text(decision.get('due_date'))}\n- Estimated cost: {text(decision.get('estimated_cost'))}\n- Success criteria: {text(decision.get('success_criteria'))}\n\n> This is a structured draft generated from the project register. Missing values remain visibly unestablished; no financial, market or regulatory fact is invented.\n"""
    return {
        "problem-brief.md": problem_doc,
        "market-sizing.md": market_doc,
        "pricing-analysis.md": pricing_doc,
        "business-case.md": economics_doc,
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--out-dir", type=Path, required=True)
    args = parser.parse_args()
    data = json.loads(args.input.read_text(encoding="utf-8"))
    if not isinstance(data, dict):
        parser.error("Input must be a JSON object")
    args.out_dir.mkdir(parents=True, exist_ok=True)
    docs = render(data)
    for name, body in docs.items():
        (args.out_dir / name).write_text(body, encoding="utf-8")
    print(f"Generated {len(docs)} commercial documents in {args.out_dir}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
