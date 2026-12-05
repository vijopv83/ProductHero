#!/usr/bin/env python3
"""Local context planning and narrow retrieval; estimates, not host token accounting."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
MAX_FILE = 512_000
MAX_OUTPUT = 64_000
MAX_IDS = 20


def read(root, name):
    rel = Path(name)
    if rel.is_absolute() or not rel.parts or '..' in rel.parts:
        raise ValueError("Unsafe relative path")
    if name != "SKILL.md" and rel.parts[0] not in {
        "modules", "references", "workflows", "context", "domains",
        "business-modules", "commercial", "ui-kit", "capabilities", "examples", "evals"
    }:
        raise ValueError("Not an approved skill reference")
    if rel.suffix not in {".md", ".json"} or any(p.startswith(".") for p in rel.parts):
        raise ValueError("Not an approved reference type")
    if rel.parts[0] == "commercial" and rel.parts[1:2] != ("references",):
        raise ValueError("Commercial project data is not skill context")
    if rel.parts[0] == "capabilities" and name not in {
        "capabilities/registry.json", "capabilities/review.json"
    }:
        raise ValueError("Do not retrieve evidence files")
    if rel.parts[0] == "examples" and name not in {
        "examples/capability-cookbook.md", "examples/capability-coverage.json"
    }:
        raise ValueError("Do not retrieve example application data")
    if rel.parts[0] == "ui-kit" and name not in {
        "ui-kit/README.md", "ui-kit/components.json", "ui-kit/enterprise-components.json"
    }:
        raise ValueError("Not a UI kit reference")
    path = root
    for part in rel.parts:
        path = path / part
        if path.is_symlink():
            raise ValueError("Symlink denied")
    if not path.is_file() or path.stat().st_size > MAX_FILE:
        raise ValueError("Missing or oversized reference: " + name)
    return path.read_text(encoding="utf-8")


def size(content):
    b = len(content.encode("utf-8"))
    return {"bytes": b, "estimated_tokens": math.ceil(b / 4)}


def config(root=ROOT):
    return json.loads(read(root, "context/routing.json"))


def plan(mode, intent, stage=None, supplements=(), root=ROOT, budget=None):
    cfg = config(root)
    if mode not in cfg["modes"] or intent not in cfg["intents"]:
        raise ValueError("Unknown mode or intent")
    if (mode == "maintenance") != (intent == "maintenance"):
        raise ValueError("Skill maintenance requires maintenance mode and intent")
    valid = cfg["intents"][intent]
    if stage and stage not in valid:
        raise ValueError("Stage not applicable to intent")
    if mode == "quick" and intent in {"build", "import", "maintenance"}:
        raise ValueError("Quick mode cannot bypass full build/import/maintenance")
    if intent in {"build", "import"} and mode not in {"deep", "comprehensive"}:
        raise ValueError("New build/import requires deep or comprehensive scope")
    if not stage and valid:
        stage = valid[0]
    required = ["SKILL.md"]
    if stage:
        required += cfg["stages"][stage]
    if intent == "maintenance":
        required += cfg["mandatoryMaintenance"]
    if intent in {"improve", "build", "import", "audit", "test"}:
        if stage in {"design", "build", "verify"}:
            required += cfg["supplements"]["ui"]
        if intent == "build" and stage in {"design", "build", "verify"}:
            required += cfg["supplements"]["new-prototype"]
    if intent == "commercial":
        required += cfg["supplements"]["commercial"]
    for key in supplements:
        if key not in cfg["supplements"]:
            raise ValueError("Unknown supplement: " + key)
        required += cfg["supplements"][key]
    required = list(dict.fromkeys(required))
    items = []
    for path in required:
        content = read(root, path)
        hints = cfg.get("quickSections", {}).get(path, []) if mode == "quick" else []
        for heading in hints:
            section(content, heading)  # fail if the reference has drifted
        item = {"path": path, **size(content),
                "sha256": hashlib.sha256(content.encode("utf-8")).hexdigest()}
        if hints:
            item["starting_sections"] = hints
            item["estimated_starting_section_tokens"] = sum(size(section(content, h))["estimated_tokens"] for h in hints)
        items.append(item)
    total = sum(x["estimated_tokens"] for x in items)
    limit = cfg["modes"][mode] if budget is None else budget
    if limit < 1:
        raise ValueError("Budget must be positive")
    return {"mode": mode, "intent": intent, "stage": stage,
            "remaining_stages": valid[valid.index(stage)+1:] if stage else [],
            "references": items, "estimated_full_read_tokens": total,
            "budget": limit, "budget_status": "OVER_ESTIMATE" if total > limit else "WITHIN_ESTIMATE",
            "estimated_starting_tokens": sum(x.get("estimated_starting_section_tokens", x["estimated_tokens"]) for x in items),
            "guidance": "Path-only plan; select relevant sections, never omit mandatory checks. "
                        "Load later stages only when reached; verify source and checkpoint freshness. "
                        "Budget is advisory, not actual model usage."}


def section(content, heading):
    lines = content.splitlines(keepends=True)
    headings = []
    fence = None
    for i, line in enumerate(lines):
        f = re.match(r"^\s*(`{3,}|~{3,})", line)
        if f:
            marker = f.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence:
            continue
        m = re.match(r"^(#{1,6})\s+(.+?)\s*$", line)
        if m:
            headings.append((i, len(m.group(1)), m.group(2).rstrip("#").strip()))
    matches = [(i, level) for i, level, title in headings if title == heading]
    if len(matches) != 1:
        raise ValueError("Heading must match exactly once; use headings first")
    start, level = matches[0]
    end = next((i for i, depth, _ in headings if i > start and depth <= level), len(lines))
    return "".join(lines[start:end])


def records(root, name, ids):
    cfg = config(root)
    key = cfg["readableJson"].get(name)
    if not key or not ids or len(ids) > MAX_IDS or len(set(ids)) != len(ids):
        raise ValueError("Select 1–20 unique IDs from an approved catalogue")
    doc = json.loads(read(root, name))
    rows = doc if key == "$" else doc[key]
    index = {}
    for row in rows:
        for r in [row] + row.get("checks", []):
            if r["id"] in index:
                raise ValueError("Duplicate catalogue ID")
            index[r["id"]] = r
    if any(i not in index for i in ids):
        raise ValueError("Unknown catalogue ID")
    return json.dumps([index[i] for i in ids], ensure_ascii=False, separators=(",", ":"))


def emit(content, limit=MAX_OUTPUT):
    if not 1 <= limit <= MAX_OUTPUT:
        raise ValueError("Invalid output byte limit")
    if len(content.encode("utf-8")) > limit:
        raise ValueError("Output budget exceeded; select narrower headings/IDs or explicitly raise limit")
    print(content)


def checkpoint_status(doc, revision, dirty_state, root=ROOT):
    """Validate supplied revision and reference hashes; never certify product behavior."""
    if doc.get("schema") != 1 or not re.fullmatch(r"[0-9a-f]{40}", revision):
        raise ValueError("Expected schema 1 and full current Git SHA")
    if dirty_state not in {"clean", "dirty", "unknown"}:
        raise ValueError("Invalid worktree state")
    reasons = []
    if doc.get("source_revision") != revision:
        reasons.append("Source revision changed")
    if dirty_state != "clean" or doc.get("dirty_state") != "clean":
        reasons.append("Dirty or unknown worktree requires source inspection")
    refs = doc.get("reference_hashes")
    if not isinstance(refs, list) or not refs:
        reasons.append("No reference hashes recorded")
        refs = []
    if len(refs) > 200:
        raise ValueError("Too many checkpoint references")
    seen = set()
    for entry in refs:
        path = entry["path"]
        if path in seen:
            raise ValueError("Duplicate checkpoint path")
        seen.add(path)
        current = hashlib.sha256(read(root, path).encode("utf-8")).hexdigest()
        if current != entry.get("sha256"):
            reasons.append("Reference changed: " + path)
    return {"status": "REVALIDATE" if reasons else "MATCHED_REFERENCES",
            "reasons": reasons, "limitation": "Supplied Git state is not independently verified; "
            "inspect source and rerun applicable tests before using prior evidence."}


def compare(doc):
    """Compare real, externally captured matched usage; no invented numbers."""
    if not isinstance(doc, list) or not doc:
        raise ValueError("Expected nonempty matched benchmark rows")
    rows = []
    seen = set()
    for row in doc:
        task = row["task"]
        if not isinstance(task, str) or not task.strip() or task in seen:
            raise ValueError("Unique task IDs required")
        seen.add(task)
        if not row.get("model") or not row.get("fixture_sha256") or not row.get("source"):
            raise ValueError("Model, fixture hash and actual telemetry source required")
        old, new = row["baseline_input_tokens"], row["candidate_input_tokens"]
        if type(old) is not int or type(new) is not int or old <= 0 or new < 0:
            raise ValueError("Invalid measured token counts")
        rows.append({"task": task, "baseline_input_tokens": old, "candidate_input_tokens": new,
                     "reduction_pct": round(100 * (old-new) / old, 2),
                     "acceptance_passed": row.get("acceptance_passed") is True})
    old = sum(x["baseline_input_tokens"] for x in rows)
    new = sum(x["candidate_input_tokens"] for x in rows)
    return {"rows": rows, "weighted_reduction_pct": round(100*(old-new)/old, 2),
            "all_acceptance_passed": all(x["acceptance_passed"] for x in rows),
            "limitation": "User-supplied telemetry; verify provenance and matched host settings independently."}


def main(argv=None):
    p = argparse.ArgumentParser(description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)
    q = sub.add_parser("plan")
    q.add_argument("--mode", required=True)
    q.add_argument("--intent", required=True)
    q.add_argument("--stage")
    q.add_argument("--with", dest="supplements", action="append", default=[])
    q.add_argument("--budget", type=int)
    q = sub.add_parser("section")
    q.add_argument("path"); q.add_argument("heading")
    q.add_argument("--max-bytes", type=int, default=12000)
    q = sub.add_parser("headings"); q.add_argument("path")
    q = sub.add_parser("records")
    q.add_argument("path"); q.add_argument("ids", nargs="+")
    q.add_argument("--max-bytes", type=int, default=12000)
    q = sub.add_parser("benchmark"); q.add_argument("telemetry", type=Path)
    q = sub.add_parser("checkpoint-check"); q.add_argument("checkpoint", type=Path)
    q.add_argument("--revision", required=True)
    q.add_argument("--dirty-state", choices=["clean","dirty","unknown"], required=True)
    a = p.parse_args(argv)
    try:
        if a.command == "plan":
            emit(json.dumps(plan(a.mode, a.intent, a.stage, a.supplements, budget=a.budget),
                            ensure_ascii=False, separators=(",", ":")))
        elif a.command == "section":
            if not a.path.endswith(".md"):
                raise ValueError("Markdown only")
            emit(section(read(ROOT, a.path), a.heading), a.max_bytes)
        elif a.command == "headings":
            if not a.path.endswith(".md"):
                raise ValueError("Markdown only")
            emit("\n".join(l for l in read(ROOT,a.path).splitlines() if re.match(r"^#{1,6} ",l)))
        elif a.command == "records":
            emit(records(ROOT, a.path, a.ids), a.max_bytes)
        elif a.command == "checkpoint-check":
            result = checkpoint_status(json.loads(a.checkpoint.read_text(encoding="utf-8")),
                                       a.revision, a.dirty_state)
            emit(json.dumps(result, separators=(",", ":")))
            return 1 if result["status"] == "REVALIDATE" else 0
        else:
            emit(json.dumps(compare(json.loads(a.telemetry.read_text(encoding="utf-8"))),
                            separators=(",", ":")))
        return 0
    except (OSError, ValueError, KeyError, TypeError, UnicodeError) as exc:
        print("ERROR:", exc, file=sys.stderr)
        return 2


if __name__ == "__main__":
    sys.exit(main())
