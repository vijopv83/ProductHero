#!/usr/bin/env python3
"""Transparent, dependency-free commercial calculators. Planning aid only."""
from __future__ import annotations
import argparse, json, math
from pathlib import Path
from typing import Any


def number(data: dict[str, Any], key: str, minimum: float = 0) -> float:
    value = data.get(key)
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not math.isfinite(value):
        raise ValueError(f"{key} must be a finite number")
    value = float(value)
    if value < minimum:
        raise ValueError(f"{key} must be >= {minimum}")
    return value


def unit_economics(data: dict[str, Any]) -> dict[str, Any]:
    revenue = number(data, "monthly_revenue_per_customer")
    variable = number(data, "monthly_variable_cost_per_customer")
    fixed = number(data, "monthly_fixed_cost")
    cac = number(data, "customer_acquisition_cost")
    churn = number(data, "monthly_logo_churn_rate")
    if churn >= 1:
        raise ValueError("monthly_logo_churn_rate must be < 1; use a decimal such as 0.02 for 2%")
    contribution = revenue - variable
    margin = contribution / revenue if revenue > 0 else None
    break_even = math.ceil(fixed / contribution) if contribution > 0 else None
    payback = cac / contribution if contribution > 0 else None
    ltv = contribution / churn if contribution > 0 and churn > 0 else None
    ltv_cac = ltv / cac if ltv is not None and cac > 0 else None
    return {
        "model": "unit_economics", "currency": data.get("currency", "UNSPECIFIED"),
        "monthly_revenue_per_customer": revenue,
        "monthly_variable_cost_per_customer": variable,
        "monthly_contribution_per_customer": round(contribution, 2),
        "gross_margin_pct": round(margin * 100, 2) if margin is not None else None,
        "monthly_fixed_cost": fixed, "break_even_customers": break_even,
        "customer_acquisition_cost": cac,
        "cac_payback_months": round(payback, 2) if payback is not None else None,
        "monthly_logo_churn_rate_pct": round(churn * 100, 2),
        "simple_contribution_ltv": round(ltv, 2) if ltv is not None else None,
        "simple_ltv_to_cac": round(ltv_cac, 2) if ltv_cac is not None else None,
        "limitations": [
            "Steady-state single-customer-unit model; revenue and costs must use the same unit and period.",
            "Simple LTV = monthly contribution / monthly logo churn; excludes discounting, expansion, contraction, cohorts and survival curves.",
            "CAC payback excludes onboarding cash flows, financing costs and collection delays.",
            "Tax, working capital, capital expenditure and one-off implementation are excluded unless included in costs.",
            "A non-positive contribution has no finite break-even customer count under these assumptions."
        ], "notes": data.get("notes", "")
    }


def customer_roi(data: dict[str, Any]) -> dict[str, Any]:
    implementation = number(data, "implementation_cost")
    recurring = number(data, "annual_recurring_cost")
    savings = number(data, "annual_cash_savings")
    contribution = number(data, "annual_incremental_contribution_profit")
    loss_reduction = number(data, "annual_expected_loss_reduction")
    capacity = number(data, "annual_monetized_capacity_value")
    benefits = savings + contribution + loss_reduction + capacity
    year_one_cost = implementation + recurring
    year_one_net = benefits - year_one_cost
    roi = year_one_net / year_one_cost * 100 if year_one_cost > 0 else None
    recurring_net = benefits - recurring
    payback = implementation / (recurring_net / 12) if implementation > 0 and recurring_net > 0 else (0 if implementation == 0 and recurring_net > 0 else None)
    return {
        "model": "customer_roi", "currency": data.get("currency", "UNSPECIFIED"),
        "annual_cash_savings": savings,
        "annual_incremental_contribution_profit": contribution,
        "annual_expected_loss_reduction": loss_reduction,
        "annual_monetized_capacity_value": capacity,
        "total_annual_benefit": round(benefits, 2),
        "implementation_cost": implementation, "annual_recurring_cost": recurring,
        "year_one_total_cost": round(year_one_cost, 2),
        "year_one_net_benefit": round(year_one_net, 2),
        "year_one_roi_pct": round(roi, 2) if roi is not None else None,
        "simple_payback_months": round(payback, 2) if payback is not None else None,
        "limitations": [
            "Use cash savings and incremental contribution profit, not gross revenue, as benefits.",
            "Capacity value is included only if demonstrably monetized or it avoids a real cost.",
            "Avoid double-counting cash savings, contribution profit, expected loss reduction and monetized capacity.",
            "Expected loss reduction must be probability-weighted, evidenced and not treated as guaranteed savings.",
            "Annual model excludes discounting, tax, ramp-up, adoption changes and multi-year cash flows.",
            "Payback assumes benefits and recurring costs accrue evenly through the year."
        ], "notes": data.get("notes", "")
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("model", choices=["unit-economics", "roi"])
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        if not isinstance(data, dict):
            raise ValueError("Input JSON must contain an object")
        result = unit_economics(data) if args.model == "unit-economics" else customer_roi(data)
        rendered = json.dumps(result, indent=2, ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
