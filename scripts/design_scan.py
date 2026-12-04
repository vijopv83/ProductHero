#!/usr/bin/env python3
"""Local static design scan and limited HTML contract preservation (stdlib only)."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "starter" / "scripts"))
from ui_quality_check import scan_file

EXT = {".html", ".htm", ".css", ".js", ".mjs", ".ts", ".tsx", ".jsx"}
EXCLUDED = {".git", "node_modules", "dist", "vendor", "__pycache__"}

class Contracts(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.counts = Counter()

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        # Hash values so snapshot doesn't contain literal field IDs/URLs/handlers.
        for key, value in sorted(a.items()):
            if value is None:
                continue
            if key in {"id", "data-testid", "data-test", "data-cy"} or (
                tag in {"input", "select", "textarea", "button"} and key == "name"
            ) or (tag == "a" and key == "href") or (
                tag == "form" and key in {"action", "method"}
            ) or key.startswith("on"):
                digest = hashlib.sha256(json.dumps([tag, key, value], ensure_ascii=False).encode()).hexdigest()
                self.counts[digest] += 1
        if tag in {"form", "input", "select", "textarea", "button", "a"}:
            self.counts["tag:" + tag] += 1

def files_for(target: Path):
    if target.is_file() and target.suffix.lower() in EXT:
        return [target], target.parent
    if not target.is_dir():
        raise ValueError("Missing or unsupported target: " + str(target))
    files = sorted(p for p in target.rglob("*") if p.is_file() and not p.is_symlink()
                   and p.suffix.lower() in EXT
                   and not any(x in EXCLUDED for x in p.relative_to(target).parts))
    if not files:
        raise ValueError("No supported source files in target: " + str(target))
    return files, target

def inspect(target):
    files, root = files_for(target)
    inventory, findings = {}, []
    for p in files:
        rel = p.relative_to(root).as_posix()
        source = p.read_text(encoding="utf-8")
        for finding in scan_file(p):
            if finding.get("rule") == "IO001":
                raise ValueError(finding["message"])
            findings.append({**finding, "file": rel})
        if p.suffix.lower() in {".html", ".htm"}:
            parser = Contracts()
            parser.feed(source)
            parser.close()
            inventory[rel] = dict(sorted(parser.counts.items()))
    return {"schema": 1, "html_contracts": inventory}, findings, len(files)

def compare(before, after):
    if not isinstance(before, dict) or before.get("schema") != 1 or not isinstance(before.get("html_contracts"), dict):
        raise ValueError("Invalid snapshot schema")
    if not before["html_contracts"]:
        raise ValueError("Snapshot contains no static HTML contracts; use functional tests")
    removed = []
    for path, counts in before["html_contracts"].items():
        if not isinstance(path, str) or not isinstance(counts, dict):
            raise ValueError("Invalid snapshot entry")
        current = after["html_contracts"].get(path, {})
        if path not in after["html_contracts"]:
            removed.append({"file": path, "contract": "HTML file removed", "count": 1})
        for key, count in counts.items():
            if not isinstance(key, str) or not isinstance(count, int) or isinstance(count, bool) or count < 1:
                raise ValueError("Invalid snapshot count")
            difference = count - current.get(key, 0)
            if difference > 0:
                removed.append({"file": path, "contract": key, "count": difference})
    return removed

def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("target", type=Path)
    ap.add_argument("--json", action="store_true")
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--snapshot", type=Path)
    mode.add_argument("--baseline", type=Path)
    args = ap.parse_args(argv)
    try:
        snapshot, findings, scanned = inspect(args.target.resolve())
        removals = []
        if args.baseline:
            removals = compare(json.loads(args.baseline.read_text(encoding="utf-8")), snapshot)
        if args.snapshot:
            if not snapshot["html_contracts"]:
                raise ValueError("No static HTML to inventory")
            with args.snapshot.open("x", encoding="utf-8") as out:
                json.dump(snapshot, out, indent=2)
                out.write("\n")
        critical = any(f.get("severity") == "critical" for f in findings)
        report = {"status": "FINDINGS" if findings or removals else "NO_STATIC_FINDINGS",
                  "files_scanned": scanned, "findings": findings, "removed_contracts": removals,
                  "browser": "NOT RUN", "functional": "NOT RUN",
                  "preservation": "COMPARED_STATIC_ONLY" if args.baseline else "NOT COMPARED"}
        print(json.dumps(report, indent=2) if args.json else
              f"{report['status']}: {scanned} files; {len(findings)} findings; "
              f"{len(removals)} removed contracts; browser and functional checks NOT RUN. "
              "Use --json for evidence.")
        return 1 if critical or removals else 0
    except (OSError, ValueError, TypeError) as exc:
        print(json.dumps({"status": "SCAN_ERROR", "message": str(exc),
                          "browser": "NOT RUN", "functional": "NOT RUN"}) if args.json else
              f"SCAN_ERROR: {exc}", file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
