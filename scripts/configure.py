#!/usr/bin/env python3
"""Interactive local ProductHero configuration; prints a prompt, never launches an agent."""
import sys
from select_packs import load_catalog, resolve_selection

TASKS = ["Build new prototype", "Improve existing prototype", "Read-only review"]
MODES = ["Automatic", "Operate", "Persuade", "Read", "Experience"]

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

def configure(packs, ask=input, show=print):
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
    scope = ask("Approved requirements / change / review scope (optional): ").strip() or "Inspect approved requirements in the product workspace; clarify material gaps."
    selected = resolve_selection(packs, primary, secondary, overlays, business, fund)
    return {"name":name,"task":task,"mode":mode,"scope":scope,"selection":selected}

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
    if config["task"] == TASKS[2]:
        lines += ["Read-only: report evidence-backed findings and next steps. Do not edit source, tests or baseline."]
    else:
        lines += ["Reuse approved local UI components and CSS. Build the actual interactive static HTML with synthetic data and three application themes. Verify relevant workflows and protected regression; return runnable HTML, traceability, actual test evidence and blockers."]
    return "\n".join(lines)

def main():
    if not sys.stdin.isatty():
        print("Run interactively in a terminal. In Codex, ask the configuration questions in the conversation instead; do not start a blocking subprocess.",file=sys.stderr)
        return 2
    try:
        packs = load_catalog()
        config = configure(packs)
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
