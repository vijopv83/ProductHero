#!/usr/bin/env python3
"""Validate required themes, token references and core WCAG contrast pairs."""
from __future__ import annotations
import argparse, json, re, sys
from pathlib import Path

REQUIRED_THEMES = ("light", "mono", "dark")
REQUIRED = ("canvas", "panel", "ink", "muted", "line", "accent", "on-accent", "success", "danger", "focus", "soft")
HEX = re.compile(r"^#([0-9a-fA-F]{6})$")


def luminance(hex_color: str) -> float:
    match = HEX.match(hex_color)
    if not match:
        raise ValueError(f"Expected six-digit hex color, got {hex_color!r}")
    raw = match.group(1)
    channels = [int(raw[i:i+2], 16) / 255 for i in (0, 2, 4)]
    linear = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    x, y = sorted((luminance(a), luminance(b)), reverse=True)
    return (x + 0.05) / (y + 0.05)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", default="design-system/tokens.json")
    ap.add_argument("--css", default="site/design/assets/tokens.css")
    ap.add_argument("--min-text", type=float, default=4.5)
    ap.add_argument("--min-ui", type=float, default=3.0)
    args = ap.parse_args()
    try:
        data = json.loads(Path(args.config).read_text(encoding="utf-8"))
        themes = data.get("themes", {})
        missing_themes = set(REQUIRED_THEMES) - set(themes)
        if missing_themes:
            raise ValueError(f"Missing themes: {sorted(missing_themes)}")
        css = Path(args.css).read_text(encoding="utf-8")
        failures = []
        for theme in REQUIRED_THEMES:
            values = themes[theme]
            missing = [key for key in REQUIRED if key not in values]
            if missing:
                failures.append(f"{theme}: missing tokens {missing}")
                continue
            for key in REQUIRED:
                if not isinstance(values[key], str) or not values[key].strip():
                    failures.append(f"{theme}: {key} is not a non-empty string")
            # Text contrast pairs. UI border/focus contrast is checked separately.
            for foreground, background, label in (
                ("ink", "canvas", "ink/canvas"),
                ("ink", "panel", "ink/panel"),
                ("muted", "canvas", "muted/canvas"),
                ("muted", "panel", "muted/panel"),
                ("on-accent", "accent", "on-accent/accent"),
                ("success", "panel", "success/panel"),
                ("danger", "panel", "danger/panel"),
            ):
                try:
                    ratio = contrast(values[foreground], values[background])
                    if ratio < args.min_text:
                        failures.append(f"{theme}: {label} contrast {ratio:.2f}:1 < {args.min_text}:1")
                except ValueError as exc:
                    failures.append(f"{theme}: {label}: {exc}")
            try:
                focus_ratio = contrast(values["focus"], values["panel"])
                if focus_ratio < args.min_ui:
                    failures.append(f"{theme}: focus/panel contrast {focus_ratio:.2f}:1 < {args.min_ui}:1")
            except ValueError as exc:
                failures.append(f"{theme}: focus/panel: {exc}")
            selector = f':root[data-theme="{theme}"]'
            if selector not in css:
                failures.append(f"generated CSS missing selector {selector}")
        components = data.get("components", {})
        defined = set(re.findall(r"--([a-zA-Z0-9_-]+)\s*:", css))
        for key, value in components.items():
            if not isinstance(value, str):
                failures.append(f"component token {key} must be a string")
                continue
            for ref in re.findall(r"var\(--([a-zA-Z0-9_-]+)\)", value):
                if ref not in defined and ref not in {k for theme in themes.values() for k in theme}:
                    failures.append(f"component token {key} references undefined --{ref}")
        if failures:
            print("FAIL: design token validation")
            for failure in failures:
                print("- " + failure)
            return 1
        print("PASS: all required themes, semantic tokens, component references and core contrast pairs")
        return 0
    except (OSError, json.JSONDecodeError, ValueError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
