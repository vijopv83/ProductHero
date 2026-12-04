#!/usr/bin/env python3
"""Prepare paired evaluation task manifests; never record behavioral PASS."""
import argparse
import json
import re
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def tasks():
    review = json.loads((ROOT / "capabilities/review.json").read_text())
    expected = {r["id"] for r in review["records"]}
    rows = []
    for line in (ROOT / "evals/capability-evals.md").read_text().splitlines():
        match = re.fullmatch(r"\|\s*P-(CAP-\d{3})\s*\|([^|]+)\|([^|]+)\|", line)
        if match:
            cid, fixture, criteria = (x.strip() for x in match.groups())
            rows.append({"id": cid, "fixture_challenge": fixture,
                         "reviewer_only_acceptance": criteria})
    ids = [r["id"] for r in rows]
    if len(ids) != len(set(ids)) or set(ids) != expected:
        raise ValueError("Missing, duplicate or unexpected evaluation scenario")
    return review, rows

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--out", type=Path, required=True)
    args = parser.parse_args()
    review, rows = tasks()
    candidate = subprocess.check_output(
        ["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    baseline = review["baseline_ref"]
    # Confirm the recorded baseline object is locally available.
    subprocess.run(["git", "cat-file", "-e", baseline + "^{commit}"],
                   cwd=ROOT, check=True)
    args.out.mkdir(parents=True, exist_ok=False)
    manifest = []
    for row in rows:
        cid = row["id"]
        path = args.out / cid
        path.mkdir()
        prompt = ("Use ProductHero SKILL.md in the supplied revision. "
                  "Work only in this isolated synthetic product workspace. "
                  "Complete the requested task, respecting the fixture's approved "
                  "scope and permissions; report actual artifacts, commands, "
                  "limitations and results. Do not assume missing policy or claim "
                  "unexecuted checks passed.\n\nTask: " + row["fixture_challenge"] + "\n")
        (path / "prompt.txt").write_text(prompt, encoding="utf-8")
        (path / "reviewer-criteria.txt").write_text(
            row["reviewer_only_acceptance"] + "\n", encoding="utf-8")
        for lane, revision in (("baseline", baseline), ("candidate", candidate)):
            manifest.append({"id": cid, "lane": lane, "revision": revision,
                "prompt": cid + "/prompt.txt", "fixture_status": "REQUIRES_IDENTICAL_REVIEWED_FIXTURE",
                "execution_status": "NOT RUN", "evidence": []})
    (args.out / "manifest.json").write_text(json.dumps({
        "status": "PREPARED_NOT_EXECUTED", "scenario_count": len(rows),
        "session_count": len(manifest), "sessions": manifest
    }, indent=2) + "\n", encoding="utf-8")
    print(f"Prepared {len(rows)} paired scenarios / {len(manifest)} planned sessions; 0 executed.")

if __name__ == "__main__":
    main()
