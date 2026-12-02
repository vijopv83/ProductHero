#!/usr/bin/env python3
"""Compatibility entry point; implementation lives with the starter project."""
from pathlib import Path
import runpy, sys
root=Path(__file__).resolve().parents[1]
args=sys.argv[1:]
if "--config" not in args:
    args += ["--config", str(root / "starter/design-system/tokens.json")]
if "--output" not in args:
    args += ["--output", str(root / "starter/site/design/assets/tokens.css")]
sys.argv=[sys.argv[0]]+args
runpy.run_path(str(root / "starter" / "scripts" / "generate_design_tokens.py"), run_name="__main__")
