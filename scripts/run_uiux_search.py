#!/usr/bin/env python3
"""Optional adapter for an independently installed UI UX Pro Max search.py."""
from __future__ import annotations
import argparse, os, subprocess, sys
from pathlib import Path


def find_engine(root: Path) -> Path | None:
    candidates = []
    env_path = os.environ.get("UIPRO_SEARCH_SCRIPT")
    if env_path:
        candidates.append(Path(env_path).expanduser())
    for base in (root, Path.home()):
        for folder in (".agents/skills", ".claude/skills", ".codex/skills", ".github/skills"):
            candidates.append(base / folder / "ui-ux-pro-max" / "scripts" / "search.py")
    for candidate in candidates:
        if candidate.is_file():
            return candidate.resolve()
    return None


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--query", required=True)
    ap.add_argument("--mode", choices=("design-system", "ux", "stack"), default="design-system")
    ap.add_argument("--project", default="Product Prototype")
    ap.add_argument("--root", default=".", help="Project root for persisted output")
    ap.add_argument("--page", help="Optional page override name; design-system mode only")
    ap.add_argument("--density", type=int, choices=range(1, 11))
    ap.add_argument("--motion", type=int, choices=range(1, 11))
    ap.add_argument("--variance", type=int, choices=range(1, 11))
    args = ap.parse_args()
    root = Path(args.root).resolve()
    engine = find_engine(root)
    if not engine:
        print("NOT AVAILABLE: UI UX Pro Max search.py was not found.", file=sys.stderr)
        print("Install the upstream skill separately or use Product Prototype OS local design guidance.", file=sys.stderr)
        print("See references/ui-ux-pro-max-integration.md for installation and safe fallback.", file=sys.stderr)
        return 2
    cmd = [sys.executable, str(engine), args.query]
    if args.mode == "design-system":
        cmd += ["--design-system", "--persist", "--preview", "--tokens", "css", "-p", args.project, "--output-dir", str(root)]
        if args.page:
            cmd += ["--page", args.page]
        if args.density is not None:
            cmd += ["--density", str(args.density)]
        if args.motion is not None:
            cmd += ["--motion", str(args.motion)]
        if args.variance is not None:
            cmd += ["--variance", str(args.variance)]
    elif args.mode == "ux":
        cmd += ["--domain", "ux"]
    else:
        cmd += ["--stack", "html-tailwind"]
    print("Running optional design intelligence:", " ".join(cmd))
    print("Existing design files are not force-overwritten by this adapter.")
    return subprocess.run(cmd, cwd=root).returncode

if __name__ == "__main__":
    raise SystemExit(main())
