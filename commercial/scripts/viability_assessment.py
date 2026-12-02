#!/usr/bin/env python3
"""Evidence-gated idea viability scorecard. Advisory, not predictive."""
from __future__ import annotations
import argparse, csv, json
from pathlib import Path
from typing import Any

WEIGHTS = {
    "problem_severity": 15, "customer_demand": 15, "willingness_to_pay": 10,
    "market_opportunity": 10, "competitive_differentiation": 10,
    "technical_feasibility": 10, "regulatory_feasibility": 10,
    "distribution_capability": 5, "profitability": 10, "strategic_alignment": 5,
}
GATES = ["problem_is_real", "buyer_access", "regulatory_path", "technical_path", "plausible_unit_economics"]


def load_evidence_ids(path: Path | None) -> set[str] | None:
    if path is None:
        return None
    with path.open(newline="", encoding="utf-8-sig") as f:
        return {r.get("evidence_id", "").strip() for r in csv.DictReader(f) if r.get("evidence_id", "").strip()}


def assess(data: dict[str, Any], evidence_ids: set[str] | None = None) -> dict[str, Any]:
    ratings = data.get("ratings", {})
    weighted = 0.0
    assessed_weight = 0
    scored, missing, invalid = {}, [], []
    for key, weight in WEIGHTS.items():
        item = ratings.get(key)
        if item is None:
            missing.append(key)
            continue
        score = item.get("score") if isinstance(item, dict) else None
        if not isinstance(score, int) or isinstance(score, bool) or not 1 <= score <= 5:
            invalid.append(f"{key}: score must be an integer from 1 to 5")
            continue
        refs = item.get("evidence_ids", [])
        if not isinstance(refs, list) or not refs:
            invalid.append(f"{key}: at least one evidence_id is required")
            continue
        if evidence_ids is not None:
            unknown = [str(ref) for ref in refs if ref not in evidence_ids]
            if unknown:
                invalid.append(f"{key}: evidence IDs not found in register: {', '.join(unknown)}")
                continue
        weighted += weight * score / 5
        assessed_weight += weight
        scored[key] = {"score": score, "weight": weight, "evidence_ids": refs}
    coverage = assessed_weight  # all weights sum to 100
    score_out = round(weighted / assessed_weight * 100, 1) if assessed_weight else None
    gates = data.get("critical_gates", {})
    gate_errors, failures, unknowns = [], [], []
    for gate in GATES:
        status = gates.get(gate, "unknown")
        if status not in {"pass", "fail", "unknown"}:
            gate_errors.append(f"{gate}: status must be pass, fail or unknown")
        elif status == "fail":
            failures.append(gate)
        elif status == "unknown":
            unknowns.append(gate)
    if invalid or gate_errors:
        recommendation = "INVALID_ASSESSMENT"
    elif failures:
        recommendation = "STOP_OR_REDESIGN"
    elif unknowns:
        recommendation = "VALIDATION_REQUIRED"
    elif coverage < 80:
        recommendation = "INSUFFICIENT_EVIDENCE"
    elif score_out is not None and score_out >= 75:
        recommendation = "PROCEED_TO_SCOPED_VALIDATION"
    elif score_out is not None and score_out >= 60:
        recommendation = "VALIDATE_WEAK_AREAS"
    else:
        recommendation = "RETHINK_OR_PIVOT"
    return {
        "project": data.get("project", "Unspecified"), "recommendation": recommendation,
        "advisory_score_out_of_100": score_out, "evidence_coverage_pct": coverage,
        "scored_dimensions": scored, "missing_dimensions": missing,
        "invalid_entries": invalid + gate_errors, "critical_gate_failures": failures,
        "critical_gate_unknowns": unknowns, "evidence_register_cross_checked": evidence_ids is not None,
        "interpretation": "Structured judgement aid, not a statistically validated predictor. A high score cannot override a failed or unknown critical gate. Replace example evidence IDs with real traceable records."
    }


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--evidence-register", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        data = json.loads(args.input.read_text(encoding="utf-8"))
        result = assess(data, load_evidence_ids(args.evidence_register))
        rendered = json.dumps(result, indent=2, ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 0 if result["recommendation"] != "INVALID_ASSESSMENT" else 2
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))
    return 2


if __name__ == "__main__":
    raise SystemExit(main())
