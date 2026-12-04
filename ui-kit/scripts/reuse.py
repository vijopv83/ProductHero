#!/usr/bin/env python3
"""Extract exact registered markup or copy the complete local workbench safely."""
import argparse
import hashlib
from html.parser import HTMLParser
import json
from pathlib import Path
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"
REGISTRY = json.loads((ROOT / "components.json").read_text(encoding="utf-8"))["components"]
VOID = set("area base br col embed hr img input link meta param source track wbr".split())

class Extract(HTMLParser):
    def __init__(self, source, name):
        super().__init__(convert_charrefs=False)
        self.source, self.name = source, name
        self.offsets = [0]
        for line in source.splitlines(keepends=True):
            self.offsets.append(self.offsets[-1] + len(line))
        self.start = None
        self.stack = []
        self.result = None
    def offset(self):
        row, col = self.getpos()
        return self.offsets[row-1] + col
    def handle_starttag(self, tag, attrs):
        if self.result is not None:
            return
        if self.start is None and dict(attrs).get("data-component") == self.name:
            self.start = self.offset()
        if self.start is not None and tag not in VOID:
            self.stack.append(tag)
    def handle_endtag(self, tag):
        if self.start is None or self.result is not None:
            return
        if not self.stack or self.stack[-1] != tag:
            raise ValueError("Unexpected HTML nesting for " + self.name)
        self.stack.pop()
        if not self.stack:
            end = self.source.index(">", self.offset()) + 1
            self.result = self.source[self.start:end]

def markup(component_id):
    component = next((c for c in REGISTRY if c["id"] == component_id), None)
    if not component:
        raise ValueError("Unknown component: " + component_id)
    name = component["selector"].split('"')[1]
    parser = Extract((SITE / "index.html").read_text(encoding="utf-8"), name)
    parser.feed(parser.source)
    if parser.result is None:
        raise ValueError("Registered component not found or unclosed: " + component_id)
    return parser.result

def verify_build():
    marker = (SITE / "assets/build-info.js").read_text(encoding="utf-8")
    match = re.search(r"window\.PH_BUILD\s*=\s*(\{.*?\});", marker, re.S)
    if not match:
        raise ValueError("Missing build marker")
    raw = re.sub(r"(?<![\w\"])(ready|version):", r'"\1":', match.group(1))
    record = json.loads(raw)
    if not record.get("ready"):
        return False
    output = SITE / "assets/daisyui.css"
    if not output.is_file() or hashlib.sha256(output.read_bytes()).hexdigest() != record.get("sha256"):
        raise ValueError("Compiled CSS does not match recorded hash")
    return True

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    commands = ap.add_subparsers(dest="cmd", required=True)
    commands.add_parser("list")
    ex = commands.add_parser("extract")
    ex.add_argument("id")
    cp = commands.add_parser("copy-workbench")
    cp.add_argument("destination", type=Path, help="New directory; existing paths are rejected")
    cp.add_argument("--allow-fallback", action="store_true", help="Explicitly accept original non-daisyUI fallback")
    args = ap.parse_args()
    try:
        if args.cmd == "list":
            for c in REGISTRY:
                print(c["id"], c["domain"], c["name"], sep=" | ")
        elif args.cmd == "extract":
            print(markup(args.id))
        else:
            dest = args.destination.resolve()
            if dest.exists():
                raise ValueError("Destination exists; refusing overwrite")
            ready = verify_build()
            if not ready and not args.allow_fallback:
                raise ValueError("Compile daisyUI first, or explicitly pass --allow-fallback")
            shutil.copytree(SITE, dest, ignore=shutil.ignore_patterns("daisyui.css") if not ready else None)
            print(str(dest / "index.html"))
            print("Compiled daisyUI" if ready else "Original fallback; daisyUI PENDING")
            print("Synthetic workbench only: adapt approved requirements and remove irrelevant examples.")
    except (OSError, ValueError) as exc:
        ap.exit(2, "ERROR: " + str(exc) + "\n")

if __name__ == "__main__":
    main()
