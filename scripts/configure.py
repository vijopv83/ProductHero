#!/usr/bin/env python3
"""Interactive local ProductHero configuration; prints a prompt, never launches an agent."""
import sys
import argparse
import json
from pathlib import Path
from select_packs import load_catalog, resolve_selection

TASKS = ["Build new prototype", "Improve existing prototype", "Read-only review", "Plan project delivery", "Prepare actual application handoff", "Design artifacts only", "Research and validate idea"]
DELIVERY_MODES = ["experiment","client-demo","mvp","developer","qa","project-management","complete"]
MODES = ["Automatic", "Operate", "Persuade", "Read", "Experience"]
PALETTE_PATH=Path(__file__).resolve().parents[1]/"ui-kit/palettes/catalog.json"

def palette_options():
    items=json.loads(PALETTE_PATH.read_text(encoding="utf-8"))["palettes"]
    return [("automatic","Automatic / preserve approved brand")]+[(p["id"],p["name"]) for p in items]+[("custom","Custom approved brand")]

def choose(label, options, ask=input, show=print, multiple=False, default=None):
    """Options are (stable value, display label); accept numbers or exact IDs/names."""
    show("\n" + label)
    for i, (key, name) in enumerate(options, 1):
        show(f"  {i:2}. {name}" + (f" [{key}]" if key != name else ""))
    suffix = " (comma-separated; Enter = skip)" if multiple else (
        f" (Enter = {default})" if default else "")
    while True:
        raw = ask("Select" + suffix + ": ").strip()
        if not raw:
            if multiple:
                return []
            if default is not None:
                return default
            show("Select one option.")
            continue
        if multiple and raw.casefold() in ("none", "skip"):
            return []
        tokens = raw.split(",") if multiple else [raw]
        found = []
        for token in tokens:
            value = token.strip()
            if value.isdecimal() and 1 <= int(value) <= len(options):
                key = options[int(value)-1][0]
            else:
                key = next((k for k,n in options
                            if value.casefold() in (k.casefold(),n.casefold())), None)
            if key is None:
                show("Invalid selection: " + value + ". Try again.")
                break
            if key not in found:
                found.append(key)
        else:
            return found if multiple else found[0]

DESIGN_PREFERENCES = {
  "product_type": [
    "Enterprise SaaS",
    "Customer portal",
    "Website",
    "Dashboard",
    "Mobile-first application"
  ],
  "personality": [
    "Professional",
    "Minimal",
    "Premium",
    "Functional",
    "Editorial",
    "Playful"
  ],
  "density": [
    "Comfortable",
    "Compact",
    "Data-dense"
  ],
  "layout": [
    "Sidebar",
    "Top navigation",
    "Hybrid"
  ],
  "appearance": [
    "Light",
    "Dark",
    "Monochrome",
    "Custom",
    "System preference"
  ],
  "device": [
    "Desktop-first",
    "Mobile-first",
    "Responsive"
  ],
  "accessibility": [
    "WCAG 2.2 AA",
    "Other explicitly approved target"
  ],
  "fidelity": [
    "Wireframe",
    "Functional prototype",
    "High fidelity"
  ],
  "audit_mode": [
    "Quick",
    "Comprehensive",
    "Targeted",
    "Regression",
    "Design Review",
    "Design System Audit",
    "Accessibility Audit",
    "Responsive Audit",
    "Workflow Audit",
    "Theme Audit",
    "Role Audit",
    "Performance Audit",
    "Visual Regression",
    "Feature Preservation",
    "Change Impact Audit",
    "Delivery Audit",
    "Audit and Improve"
  ],
  "delivery": [
    "Client demonstration",
    "Requirements validation",
    "Developer handoff",
    *DELIVERY_MODES
  ],
  "redesign": [
    "Preserve existing design",
    "Incremental improvement",
    "Full redesign"
  ]
}
def design_preferences(ask=input, show=print):
    return {key:choose(key.replace("_"," ").title(), [("automatic","Automatic / preserve approved choice")]+[(x,x) for x in options],ask,show,default=("WCAG 2.2 AA" if key=="accessibility" else "automatic")) for key,options in DESIGN_PREFERENCES.items()}

def load_preferences(path):
    value=json.loads(Path(path).read_text(encoding="utf-8"))
    if value.get("schema")!=1 or not isinstance(value.get("preferences"),dict):
        raise ValueError("Invalid design preference file")
    result=value["preferences"]
    if set(result)!=set(DESIGN_PREFERENCES) or any(v not in ["automatic",*DESIGN_PREFERENCES[k]] for k,v in result.items()):
        raise ValueError("Invalid saved preference choices")
    return result

def configure(packs, ask=input, show=print, extended=False, preferences=None):
    show("ProductHero — project configuration")
    show("Choose relevant guidance only. Blank optional answers remain unspecified.")
    name = ask("Product name: ").strip() or "[Product name]"
    task = choose("Development task", [(x,x) for x in TASKS], ask, show, default=TASKS[0])
    domain_options = [(p["id"],p["name"]) for p in packs.values() if p["kind"]=="domain"]
    primary = choose("Primary domain", domain_options, ask, show)
    secondary = choose("Additional domains (optional)", [x for x in domain_options if x[0]!=primary], ask, show, multiple=True)
    overlays = choose("BFSI specialist overlays (optional; includes BFSI parent if selected)",
                      [(p["id"],p["name"]) for p in packs.values() if p["kind"]=="bfsi"], ask, show, multiple=True)
    fund = []
    if primary in ("DOM-02","DOM-03","DOM-16") or any(x in ("DOM-02","DOM-03","DOM-16") for x in secondary):
        fund = choose("Fund Administration overlays (optional)", [(p["id"],p["name"]) for p in packs.values() if p["kind"]=="fund"], ask, show, multiple=True)
    business = choose("Business modules (optional)",
                      [(p["id"],p["name"]) for p in packs.values() if p["kind"]=="business"], ask, show, multiple=True)
    mode = choose("Design mode", [(x,x) for x in MODES], ask, show, default=MODES[0])
    palette="automatic"
    brand=""
    if task != TASKS[2]:
        palette=choose("Colour palette (optional; independent of appearance)",palette_options(),ask,show,default="automatic")
        if palette=="custom":
            brand=ask("Approved brand guideline or token file reference (optional): ").strip()
    scope = ask("Approved requirements / change / review scope (optional): ").strip() or "Inspect approved requirements in the product workspace; clarify material gaps."
    selected = resolve_selection(packs, primary, secondary, overlays, business, fund)
    result={"name":name,"task":task,"mode":mode,"palette":palette,"brand":brand,"scope":scope,"selection":selected}
    if preferences is not None: result["design_preferences"]=preferences
    elif extended: result["design_preferences"]=design_preferences(ask,show)
    return result

def format_prompt(config, packs):
    sel = config["selection"]
    def names(kind, exclude=None):
        return ", ".join(f'{packs[k]["name"]} ({k})' for k in sel["selected_ids"]
                         if packs[k]["kind"]==kind and k!=exclude) or "None selected; infer only if required."
    primary = sel["primary"]
    lines = ["$producthero", "", "Product: "+config["name"], "Task: "+config["task"],
             "Primary domain: "+packs[primary]["name"]+" ("+primary+")",
             "Additional domains: "+names("domain",primary),
             "BFSI overlays: "+names("bfsi"), "Fund Administration overlays: "+names("fund"), "Business modules: "+names("business"),
             "Design mode: "+config["mode"], "Scope: "+config["scope"], "",
             "Inspect existing requirements and source; use known decisions. Load only applicable references and lifecycle modules.",
             "Selected pack IDs: "+", ".join(sel["selected_ids"])+".",
             "Ask only unresolved material questions, one at a time in the terminal conversation. Do not repeat this configuration if already supplied.",
             "Preserve approved business rules, permissions, tests and existing UI stack. No external skills or automatic publication."]
    if config["task"] != TASKS[2]:
        palette=config.get("palette","automatic")
        lines += ["Colour palette: "+palette, "Preserve approved brand unless a change is authorized; validate semantic token contrast across light/mono/dark."]
        if palette=="custom":
            lines += ["Approved brand reference: "+(config.get("brand") or "Obtain from user; do not invent or silently change brand tokens.")]
    if config["task"] == TASKS[2]:
        lines += ["Read-only: report evidence-backed findings and next steps. Do not edit source, tests or baseline."]
    elif config["task"] == TASKS[3]:
        lines += ["Use project-management delivery mode. Collect explicit task estimates, capacity, calendar and rates; generate the project planning artifacts. Do not build or modify application source."]
    elif config["task"] == TASKS[4]:
        lines += ["Use developer delivery mode and generate the actual application implementation prompt. This is handoff preparation, not authorization to add a backend or deploy."]
    elif config["task"] == TASKS[5]:
        lines += ["Generate reviewed design artifacts and preview only; no application implementation or redesign without approval."]
    elif config["task"] == TASKS[6]:
        lines += ["Research and validate the idea; produce evidence, assumptions and commercial analysis. Do not build until explicitly requested."]
    else:
        lines += ["Reuse approved local UI components and CSS. Build the actual interactive static HTML with synthetic data and three application themes. Verify relevant workflows and protected regression; return runnable HTML, traceability, actual test evidence and blockers."]
    if config.get("design_preferences"):
        delivery=config["design_preferences"].get("delivery","automatic")
        if delivery in DELIVERY_MODES:
            lines += ["Requested artifact delivery mode: "+delivery+". Respect task restrictions; mode never authorizes source changes."]
        lines += ["Design preferences (proposals until approved):"]+[key+": "+value for key,value in config["design_preferences"].items()]
    lines += ["Apply native UI/UX audit and preservation gates proportionately; never treat untested checks as passed. WCAG 2.2 AA is the default target unless explicitly changed."]
    return "\n".join(lines)

def main():
    if not sys.stdin.isatty():
        print("Run interactively in a terminal. In Codex, ask the configuration questions in the conversation instead; do not start a blocking subprocess.",file=sys.stderr)
        return 2
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--extended",action="store_true",help="Ask optional detailed design preferences")
    parser.add_argument("--reuse-preferences",type=Path)
    parser.add_argument("--save-preferences",type=Path,help="New file in authorized product workspace; never overwrite")
    args=parser.parse_args()
    try:
        packs = load_catalog()
        saved=load_preferences(args.reuse_preferences) if args.reuse_preferences else None
        config = configure(packs,extended=args.extended or bool(args.save_preferences),preferences=saved)
        if args.save_preferences:
            with args.save_preferences.open("x",encoding="utf-8") as out:
                json.dump({"schema":1,"preferences":config["design_preferences"]},out,indent=2);out.write("\n")
        print("\n--- Copy the prompt below into Codex in your product workspace ---\n")
        print(format_prompt(config,packs))
        return 0
    except (EOFError,KeyboardInterrupt):
        print("\nCancelled; no files changed.",file=sys.stderr)
        return 130
    except (OSError,ValueError,TypeError,KeyError) as exc:
        print("ERROR:",exc,file=sys.stderr)
        return 2

if __name__=="__main__":
    sys.exit(main())
