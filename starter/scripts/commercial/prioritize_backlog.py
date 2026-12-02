#!/usr/bin/env python3
"""RICE-style ranking for discretionary features; mandatory controls are protected."""
from __future__ import annotations
import argparse, csv
from pathlib import Path


def gate_status(value: str) -> str:
    normalized = value.strip().lower()
    if normalized in {"yes", "true", "1", "mandatory"}:
        return "mandatory"
    if normalized in {"no", "false", "0", "discretionary"}:
        return "discretionary"
    return "unknown"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    with args.input.open(newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        rows = list(reader)
        fields = list(reader.fieldnames or [])
    for field in ["priority_score", "calculated_priority", "calculated_rank", "calculation_note"]:
        if field not in fields:
            fields.append(field)
    ranked = []
    for row in rows:
        gate = gate_status(row.get("mandatory_gate", ""))
        if gate == "mandatory":
            row["calculated_priority"] = "MANDATORY — protected"
            row["calculated_rank"] = ""
            row["priority_score"] = ""
            row["calculation_note"] = "Mandatory legal/regulatory/security/safety/audit/core control; never trade off against RICE."
            continue
        if gate == "unknown":
            row["calculated_priority"] = "NEEDS MANDATORY STATUS"
            row["calculated_rank"] = ""
            row["priority_score"] = ""
            row["calculation_note"] = "Classify mandatory_gate as yes or no before ranking; unknown controls are not treated as discretionary."
            continue
        try:
            reach = float(row.get("reach_per_period", ""))
            impact = float(row.get("impact", ""))
            confidence = float(row.get("confidence", ""))
            effort = float(row.get("effort_person_weeks", ""))
            if reach < 0 or impact not in {0.25, 0.5, 1.0, 2.0, 3.0} or not 0 <= confidence <= 1 or effort <= 0:
                raise ValueError
            score = reach * impact * confidence / effort
            row["priority_score"] = f"{score:.4f}"
            row["calculated_priority"] = "RANKED — decision required"
            row["calculation_note"] = "RICE-style score; review dependencies, risk, strategy and evidence before commitment."
            ranked.append((score, row))
        except (TypeError, ValueError):
            row["calculated_priority"] = "NEEDS DATA"
            row["calculated_rank"] = ""
            row["priority_score"] = ""
            row["calculation_note"] = "Provide reach >= 0, impact in 0.25/0.5/1/2/3, confidence from 0 to 1 and effort > 0."
    ranked.sort(key=lambda item: item[0], reverse=True)
    for rank, (_, row) in enumerate(ranked, start=1):
        row["calculated_rank"] = str(rank)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)
    print(f"Wrote {len(rows)} items; ranked {len(ranked)} discretionary items. Mandatory items protected.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
