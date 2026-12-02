#!/usr/bin/env python3
"""Run low/base/high scenarios for unit economics or customer ROI."""
from __future__ import annotations
import argparse, importlib.util, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location("commercial_model", HERE / "commercial_model.py")
MODEL = importlib.util.module_from_spec(SPEC)
assert SPEC and SPEC.loader
SPEC.loader.exec_module(MODEL)


def run(data):
    model = data.get("model")
    scenarios = data.get("scenarios")
    if model not in {"unit-economics", "roi"}:
        raise ValueError("model must be 'unit-economics' or 'roi'")
    if not isinstance(scenarios, dict) or not scenarios:
        raise ValueError("scenarios must be a non-empty object")
    fn = MODEL.unit_economics if model == "unit-economics" else MODEL.customer_roi
    required = ["low", "base", "high"]
    missing = [name for name in required if name not in scenarios]
    if missing:
        raise ValueError(f"scenarios must include low, base and high; missing: {', '.join(missing)}")
    output = {name: fn(scenarios[name]) for name in required}
    return {"model": model, "scenarios": output, "note": "Scenario results are assumption-sensitive planning ranges, not forecasts. Verify every input and avoid double counting."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", type=Path)
    parser.add_argument("--output", type=Path)
    args = parser.parse_args()
    try:
        result = run(json.loads(args.input.read_text(encoding="utf-8")))
        rendered = json.dumps(result, indent=2, ensure_ascii=False)
        if args.output:
            args.output.parent.mkdir(parents=True, exist_ok=True)
            args.output.write_text(rendered + "\n", encoding="utf-8")
        print(rendered)
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        parser.error(str(exc))


if __name__ == "__main__":
    raise SystemExit(main())
