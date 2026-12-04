#!/usr/bin/env python3
"""Create a NEW local static prototype starter, never overwrite an existing directory."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]

def compiled_asset(root):
    assets = root / "ui-kit/site/assets"
    css = assets / "daisyui.css"
    marker = (assets / "build-info.js").read_text(encoding="utf-8")
    match = re.search(r"window\.PH_BUILD\s*=\s*(\{.*?\});",marker,re.S)
    if not match:
        raise ValueError("Missing build marker")
    raw = re.sub(r'(?<![\w"])(ready|version):',r'"\1":',match.group(1))
    record = json.loads(raw)
    if record.get("ready") is not True:
        return None
    if record.get("version") != "5.8.3" or not css.is_file():
        raise ValueError("Missing or incompatible compiled CSS; rebuild UI kit")
    if hashlib.sha256(css.read_bytes()).hexdigest() != record.get("sha256"):
        raise ValueError("Compiled CSS hash mismatch; rebuild UI kit")
    # Bind stylesheet to the exact scanner inputs used by the local build.
    manifest = json.loads((root/"ui-kit/build-inputs.json").read_text(encoding="utf-8"))
    if manifest.get("schema") != 1 or not isinstance(manifest.get("files"), list):
        raise ValueError("Invalid CSS build inputs manifest")
    paths = manifest["files"]
    if not paths or len(paths) != len(set(paths)):
        raise ValueError("Invalid CSS input inventory")
    h = hashlib.sha256()
    for name in paths:
        rel = Path(name)
        if rel.is_absolute() or ".." in rel.parts or not (root/rel).resolve().is_relative_to(root.resolve()):
            raise ValueError("Unsafe CSS input")
        h.update(name.encode("utf-8")+b"\0")
        h.update((root/rel).read_bytes())
        h.update(b"\0")
    if h.hexdigest() != record.get("source_sha256"):
        raise ValueError("CSS source fingerprint missing/stale; rebuild UI kit")
    return css

def scaffold(destination, allow_fallback=False, root=ROOT):
    dest = Path(destination).absolute()
    if dest.exists() or dest.is_symlink():
        raise ValueError("Destination already exists; refusing overwrite")
    if dest.resolve().is_relative_to(root.resolve()):
        raise ValueError("Use a separate product workspace, outside ProductHero")
    css = compiled_asset(root)
    if css is None and not allow_fallback:
        raise ValueError("Compile UI kit first, or explicitly allow labelled original fallback with --allow-fallback")
    template = root/"prototype-runtime/template"
    # Exclusive mkdir; copy only into this new destination. On IO error report partial folder; never delete it automatically.
    dest.mkdir(parents=False,exist_ok=False)
    shutil.copytree(template/"site",dest/"site")
    assets = dest/"site/assets"
    shutil.copy2(root/"ui-kit/site/assets/foundation.css",assets)
    shutil.copy2(root/"ui-kit/site/assets/palettes.css",assets)
    for name in ["core.js","components.js","runtime.css"]:
        shutil.copy2(root/"prototype-runtime/lib"/name,assets)
    if css is not None:
        shutil.copy2(css,assets)
        index=dest/"site/index.html"
        html=index.read_text(encoding="utf-8")
        html=html.replace('data-library="native"','data-library="daisyui"',1)
        html=html.replace('<link rel="stylesheet" href="assets/foundation.css">','<link rel="stylesheet" href="assets/daisyui.css"><link rel="stylesheet" href="assets/foundation.css">',1)
        html=html.replace("Local original CSS fallback — not compiled daisyUI.","Locally compiled daisyUI; synthetic starter.",1)
        index.write_text(html,encoding="utf-8")
    for folder in ["spec","tests","evidence"]:
        (dest/folder).mkdir()
    (dest/"spec/requirements.md").write_text("# Approved requirements\n\nNo product requirements are approved by scaffolding. Record actual scope, actors, rules, exceptions and acceptance IDs here. Replace illustrative workflow and fixtures.\n",encoding="utf-8")
    (dest/"README.md").write_text("# Static prototype starter\n\nRun: python3 -m http.server 8000 --directory site\n\nIllustrative data and roles only. Replace demo rules with approved product requirements. Preserve actual tests. CSS mode: "+("verified compiled daisyUI asset" if css else "original fallback, not daisyUI")+". Recompile for new class usage; do not assume a complete domain application.\n",encoding="utf-8")
    return dest/"site/index.html"

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("destination",type=Path,help="New directory with existing parent")
    p.add_argument("--allow-fallback",action="store_true",help="Explicitly permit original local CSS when build is pending")
    a=p.parse_args()
    try:
        print(scaffold(a.destination,a.allow_fallback))
        print("Starter only; implement and test approved requirements.")
        return 0
    except (OSError,ValueError) as exc:
        print("ERROR:",exc,"; inspect any partial new destination before retrying.",file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
