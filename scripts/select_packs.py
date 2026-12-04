#!/usr/bin/env python3
"""Resolve ProductHero local domain and business references. No network or writes."""
import argparse
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
KINDS = {"domain", "bfsi", "business", "fund"}

def load_catalog(root=ROOT):
    data = json.loads((root / "domains/catalog.json").read_text(encoding="utf-8"))
    if data.get("schema") != 1:
        raise ValueError("Unsupported catalogue schema")
    ui = json.loads((root / "ui-kit/components.json").read_text(encoding="utf-8"))
    valid_components = {c["id"] for c in ui["components"]}
    packs, paths = {}, set()
    for p in data["packs"]:
        key, kind = p["id"], p["kind"]
        rel = Path(p["path"])
        if key in packs or kind not in KINDS or rel in paths:
            raise ValueError("Duplicate ID/path or invalid kind: " + key)
        if rel.is_absolute() or ".." in rel.parts:
            raise ValueError("Unsafe path: " + str(rel))
        target = (root / rel).resolve()
        if not target.is_relative_to(root.resolve()) or not target.is_file() or target.suffix != ".md":
            raise ValueError("Missing or unsafe reference: " + str(rel))
        if not set(p["components"]) <= valid_components:
            raise ValueError("Unknown component: " + key)
        parents = {"bfsi":"DOM-01", "fund":"DOM-16"}
        if kind in parents and p.get("parent") != parents[kind]:
            raise ValueError("Invalid overlay parent: " + key)
        if kind not in parents and p.get("parent"):
            raise ValueError("Unexpected parent: " + key)
        packs[key] = p
        paths.add(rel)
    if packs.get("DOM-01", {}).get("kind") != "domain":
        raise ValueError("Missing BFSI parent")
    if packs.get("DOM-16", {}).get("kind") != "domain":
        raise ValueError("Missing Fund Administration parent")
    return packs

def resolve_selection(packs, primary, domains=(), bfsi=(), business=(), fund=()):
    selected = []
    def add(key, kind):
        p = packs.get(key)
        if p is None or p["kind"] != kind:
            raise ValueError("Unknown or wrong kind for " + kind + ": " + key)
        if p.get("parent"):
            add(p["parent"], "domain")
        if key not in selected:
            selected.append(key)
    add(primary, "domain")
    for key in domains:
        add(key, "domain")
    for key in bfsi:
        add(key, "bfsi")
    for key in business:
        add(key, "business")
    for key in fund:
        add(key, "fund")
    chosen = [packs[key] for key in selected]
    return {"primary":primary, "selected_ids":selected,
            "references":[p["path"] for p in chosen],
            "design_suggestions":[{"id":p["id"],"mode":p["mode"],"direction":p["direction"]} for p in chosen],
            "existing_ui_components":list(dict.fromkeys(c for p in chosen for c in p["components"])),
            "note":"Selection only; confirm requirements, policy and scope. UI IDs reference existing example markup."}

def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("list")
    sub.add_parser("check")
    select = sub.add_parser("select")
    select.add_argument("--primary", required=True)
    for option in ("domain","bfsi","business","fund"):
        select.add_argument("--"+option, action="append", default=[])
    args = parser.parse_args(argv)
    try:
        packs = load_catalog()
        if args.command == "list":
            for p in packs.values():
                print(p["id"],p["kind"],p["name"],p["path"],sep=" | ")
        elif args.command == "check":
            print("PASS catalogue structure:",len(packs),"reference paths; not behavioral evidence")
        else:
            print(json.dumps(resolve_selection(packs,args.primary,args.domain,args.bfsi,args.business,args.fund),indent=2))
        return 0
    except (OSError, ValueError, TypeError, KeyError) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__ == "__main__":
    sys.exit(main())
