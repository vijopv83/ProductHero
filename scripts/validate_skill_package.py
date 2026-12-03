#!/usr/bin/env python3
"""Validate Product Prototype OS package structure and workflow contracts."""
from pathlib import Path
import re
import sys

ROOT = Path(__file__).resolve().parents[1]
errors = []
checks = 0

def require(condition: bool, message: str) -> None:
    global checks
    checks += 1
    if not condition:
        errors.append(message)

skill_path = ROOT / "SKILL.md"
skill = skill_path.read_text(encoding="utf-8") if skill_path.exists() else ""
require(skill.startswith("---\nname: product-prototype-os\n"), "SKILL.md frontmatter missing/invalid")
require("v1.3.2" in skill, "SKILL.md version marker missing")
require(len(skill.encode("utf-8")) <= 15000, "SKILL.md exceeded 15 KB progressive-disclosure budget")

workflow_files = {
    "grill-me": "01-grill-me.md",
    "wayfinder": "02-wayfinder.md",
    "research": "03-research.md",
    "experiment": "04-prototype-experiment.md",
    "to-questionnaire": "05-to-questionnaire.md",
    "handoff": "06-handoff.md",
    "teach": "07-teach.md",
    "wait-what": "08-wait-what.md",
    "writing-for-agents": "09-writing-for-agents.md",
    "taste": "10-design-taste-frontend.md",
}
for command, filename in workflow_files.items():
    path = ROOT / "workflows" / filename
    content = path.read_text(encoding="utf-8") if path.exists() else ""
    require(bool(content), f"Missing workflow: {path.relative_to(ROOT)}")
    require(f"`/{command}`" in content or f"/{command}" in content, f"Workflow does not name command /{command}")
    require(f"/{command}" in skill, f"Master router does not reference /{command}")

required_artifacts = [
    "references/aihero-pattern-assessment.md",
    "references/agent-workflow-routing.md",
    "templates/wayfinding/decision-map.md",
    "templates/wayfinding/decision-ticket.md",
    "templates/research/research-brief.md",
    "templates/questionnaires/stakeholder-questionnaire.md",
    "templates/handoffs/handoff.md",
    "templates/experiments/experiment-brief.md",
    "templates/learning/mission.md",
    "templates/learning/learning-record.md",
    "templates/agent-docs/review-checklist.md",
    "starter/GLOSSARY.md",
    "starter/wayfinding/MAP.md",
    "starter/research/INDEX.md",
    "starter/handoffs/README.md",
    "starter/experiments/README.md",
    "starter/learning/README.md",
    "starter/decisions/ADR-template.md",
    "evals/aihero-workflow-evals.md",
    "references/taste-skill-integration.md",
    "references/hallmark-integration.md",
    "references/impeccable-integration.md",
    ".agents/skills/design-taste-frontend/SKILL.md",
    "evals/design-skill-evals.md",
]
for rel in required_artifacts:
    require((ROOT / rel).is_file(), f"Missing required artifact: {rel}")

research = (ROOT / "workflows/03-research.md").read_text(encoding="utf-8")
require("one delegation level" in research and "must not spawn more workers" in research,
        "Research recursion guard missing")
require("stop condition" in research.lower(), "Research stop condition missing")
require("freshness" in research.lower(), "Research freshness policy missing")

prototype = (ROOT / "workflows/04-prototype-experiment.md").read_text(encoding="utf-8")
require("throwaway learning artifact" in prototype.lower(), "Throwaway experiment lane missing")
require("durable stakeholder walkthrough" in prototype.lower(), "Durable prototype lane missing")
require("do not merge" in prototype.lower(), "Experiment branch protection missing")

wayfinder = (ROOT / "workflows/02-wayfinder.md").read_text(encoding="utf-8")
for term in ["Destination", "Decisions so far", "Fog", "Out of scope", "planning-only"]:
    require(term.lower() in wayfinder.lower(), f"Wayfinder map contract missing: {term}")

handoff = (ROOT / "workflows/06-handoff.md").read_text(encoding="utf-8")
require("Redact" in handoff, "Handoff secret redaction missing")
require("canonical" in handoff.lower(), "Handoff canonical artifact references missing")

questionnaire = (ROOT / "workflows/05-to-questionnaire.md").read_text(encoding="utf-8")
require("one recipient" in questionnaire.lower(), "Questionnaire one-recipient constraint missing")
require("one idea per question" in questionnaire.lower(), "Questionnaire atomic question rule missing")

teach = (ROOT / "workflows/07-teach.md").read_text(encoding="utf-8")
require("learning-records" in teach and "high-trust primary sources" in teach,
        "Teach workspace or source quality contract missing")

wait_what = (ROOT / "workflows/08-wait-what.md").read_text(encoding="utf-8")
require("User-invoked only" in wait_what, "Wait-what user invocation constraint missing")

writing = (ROOT / "workflows/09-writing-for-agents.md").read_text(encoding="utf-8")
for term in ["progressive disclosure", "no-op test", "context load", "cognitive load"]:
    require(term in writing.lower(), f"Agent-writing principle missing: {term}")

gitmodules_path = ROOT / ".gitmodules"
gitmodules = gitmodules_path.read_text(encoding="utf-8") if gitmodules_path.exists() else ""
require('path = vendor/taste-skill' in gitmodules and
        'url = https://github.com/Leonxlnx/taste-skill.git' in gitmodules,
        "Taste Skill submodule pin missing")
taste_bridge = (ROOT / ".agents/skills/design-taste-frontend/SKILL.md").read_text(encoding="utf-8")
require("name: design-taste-frontend" in taste_bridge and
        "vendor/taste-skill/skills/taste-skill/SKILL.md" in taste_bridge,
        "Taste Skill Codex bridge is incomplete")
taste_workflow = (ROOT / "workflows/10-design-taste-frontend.md").read_text(encoding="utf-8").lower()
for term in ["public-facing", "internal operational", "node 22", "gate:"]:
    require(term in taste_workflow, f"Taste Skill workflow safeguard missing: {term}")

hallmark = (ROOT / "references/hallmark-integration.md").read_text(encoding="utf-8")
for term in ["--scope app", "--scope component", "04977e15f3dfd6ee4b74c887dac3eb52665d6c92", "audit-only", "NOT RUN"]:
    require(term in hallmark, f"Hallmark integration safeguard missing: {term}")
require("/hallmark" in skill, "Hallmark alias missing")

impeccable = (ROOT / "references/impeccable-integration.md").read_text(encoding="utf-8")
for term in ["85d0df9e210df6e5f88db32fd44657a2e34ce9f8", "Operate", "NOT RUN/BLOCKED", "--no-hooks", "DO_NOT_TRACK", "Exit 0", "exit 1", "exit 2"]:
    require(term in impeccable, f"Impeccable safeguard missing: {term}")
require("/impeccable" in skill, "Impeccable alias missing")

# Ensure all relative Markdown links in the new workflow/reference/template folders resolve.
link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+\.md)(?:#[^)]*)?\)")
for folder in ["workflows", "references", "templates", "starter"]:
    for md in (ROOT / folder).rglob("*.md"):
        text = md.read_text(encoding="utf-8", errors="replace")
        for target in link_pattern.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            require(resolved.exists(), f"Broken Markdown link in {md.relative_to(ROOT)}: {target}")

if errors:
    print(f"FAIL: {len(errors)} issue(s) across {checks} checks")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"PASS: {checks} package/workflow checks; SKILL.md {len(skill.encode('utf-8'))} bytes")
