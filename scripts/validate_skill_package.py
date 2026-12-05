#!/usr/bin/env python3
"""Validate Product Prototype OS package structure and workflow contracts."""
from pathlib import Path
import re
import subprocess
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
require(skill.startswith("---\nname: producthero\n"), "SKILL.md frontmatter missing/invalid")
version = (ROOT / "VERSION").read_text(encoding="utf-8").strip()
require(f"v{version}" in skill, "SKILL.md version marker missing")
require(len(skill.encode("utf-8")) <= 6300, "SKILL.md exceeded 6.3 KB progressive-disclosure budget")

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
}
for command, filename in workflow_files.items():
    path = ROOT / "workflows" / filename
    content = path.read_text(encoding="utf-8") if path.exists() else ""
    require(bool(content), f"Missing workflow: {path.relative_to(ROOT)}")
    require(f"`/{command}`" in content or f"/{command}" in content, f"Workflow does not name command /{command}")
    require(f"/{command}" in skill, f"Master router does not reference /{command}")

required_artifacts = [
    "scripts/prototype_policy.py",
    "tests/test_prototype_policy.py",
    "references/prototype-build-policy.md",
    "examples/aurelia-studio/prototype-policy.json",
    "templates/domain-components/README.md",
    "templates/domain-components/commerce.html",
    "scripts/design_artifacts.py",
    "references/design-artifacts.md",
    "references/actual-application-engineering.md",
    "tests/test_design_artifacts.py",
    "examples/review-journey/app.py",
    "examples/review-journey/mock/index.html",
    "scripts/project_planning.py",
    "references/project-planning.md",
    "tests/test_project_planning.py",
    "scripts/artifact_engine.py",
    "scripts/export_artifacts.py",
    "templates/artifacts/product.example.json",
    "templates/artifacts/build-actual-application.md",
    "references/artifact-management.md",
    "tests/test_artifact_engine.py",
    "requirements-artifacts.txt",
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
    "evals/design-skill-evals.md",
    "references/native-design.md",
    "references/expressive-design.md",
    "references/palette-system.md",
    "references/project-intelligence.md",
    "scripts/project-intelligence.cjs",
    "scripts/project-intelligence-core.cjs",
    "scripts/project-intelligence.test.cjs",
    "scripts/project-intelligence-cli.test.cjs",
    "scripts/verify_package.py",
    "references/ui-ux/lifecycle.md",
    "references/ui-ux/execution.md",
    "references/ui-ux/acceptance.md",
    "references/ui-ux/audit-catalog.json",
    "scripts/ui-audit-core.cjs",
    "scripts/ui-audit.cjs",
    "scripts/ui-audit.test.cjs",
    "scripts/ui-audit-cli.test.cjs",
    "scripts/ui_audit_advanced.py",
    "scripts/ui_visual_diff.py",
    "requirements-ui-audit.txt",
    "ui-kit/tests/test_ui_audit_advanced.py",
    "references/ui-ux/advanced-verification.md",
    "scripts/ui_audit_browser.py",
    "ui-kit/tests/test_ui_audit_browser.py",
    "templates/ui-ux/design-contract.md",
    "templates/ui-ux/finding.json",
    "templates/ui-ux/browser-plan.json",
    "templates/ui-ux/capabilities.json",
    "references/enterprise-components.md",
    "ui-kit/enterprise-components.json",
    "ui-kit/site/enterprise.html",
    "ui-kit/site/assets/enterprise.js",
    "ui-kit/site/assets/enterprise.css",
    "ui-kit/site/assets/enterprise-demo.js",
    "ui-kit/tests/enterprise.test.cjs",
    "ui-kit/tests/test_enterprise.py",
    "tests/test_verify_package.py",
    "references/package-verification.md",
    "ui-kit/build-inputs.json",
    "ui-kit/tests/test_palettes.py",
    ".github/workflows/validate-producthero.yml",
    "ui-kit/palettes/catalog.json",
    "ui-kit/palettes/compiler.cjs",
    "ui-kit/palettes/build.cjs",
    "ui-kit/palettes/test.cjs",
    "ui-kit/palettes/contrast-report.json",
    "ui-kit/palettes/custom.example.json",
    "ui-kit/site/assets/palettes.css",
    "ui-kit/site/palettes.html",
    "ui-kit/site/assets/palette-preview.css",
    "ui-kit/site/assets/palette-preview.js",
    "research/smartduke-design-review.md",
    "references/design-directions-catalog.md",
    "scripts/design_scan.py",
    "tests/test_native_design.py",
    "references/native-engineering.md",
    "templates/engineering/implementation-plan.md",
    "templates/engineering/execution-ledger.md",
    "evals/engineering-evals.md",
    "evals/modular-html-evals.md",
    "modules/README.md",
    "ui-kit/README.md",
    "ui-kit/components.json",
    "ui-kit/package.json",
    "ui-kit/src/ui.css",
    "ui-kit/site/index.html",
    "ui-kit/site/assets/foundation.css",
    "ui-kit/site/assets/workbench.js",
    "ui-kit/site/assets/build-info.js",
    "ui-kit/scripts/build-info.mjs",
    "ui-kit/scripts/check.mjs",
    "ui-kit/scripts/reuse.py",
    "capabilities/registry.json",
    "domains/catalog.json",
    "domains/README.md",
    "business-modules/README.md",
    "references/domain-composition.md",
    "scripts/select_packs.py",
    "scripts/configure.py",
    "scripts/scaffold.py",
    "tests/test_scaffold.py",
    "prototype-runtime/README.md",
    "prototype-runtime/components.json",
    "prototype-runtime/lib/core.js",
    "prototype-runtime/lib/components.js",
    "prototype-runtime/lib/runtime.css",
    "prototype-runtime/template/site/index.html",
    "prototype-runtime/template/site/assets/app.js",
    "prototype-runtime/tests/core.test.cjs",
    "prototype-runtime/tests/test_browser.py",
    "tests/test_configure.py",
    "tests/test_pack_selection.py",
    "capabilities/bootstrap-v1.6.0.json",
    "capabilities/review.json",
    "references/capability-preservation.md",
    "scripts/check_capabilities.py",
    "tests/test_capability_gate.py",
    "evals/capability-evals.md",
    "templates/capabilities/evidence.md",
    "ui-kit/tests/test_workbench.py",
    "modules/01-requirements.md",
    "modules/02-evidence.md",
    "modules/03-design.md",
    "modules/04-build-html.md",
    "modules/05-verify.md",
    "modules/06-deliver.md",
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

native = (ROOT / "references/native-design.md").read_text(encoding="utf-8")
for term in ["Persuade", "Operate", "Read", "Experience", "Mandatory", "scripts/design_scan.py", "No external design skill"]:
    require(term in native, f"Native design capability missing: {term}")
for rel in [".gitmodules", "vendor/taste-skill", ".agents/skills/design-taste-frontend", "scripts/run_uiux_search.py", "references/ui-ux-pro-max-integration.md", "references/taste-skill-integration.md", "references/hallmark-integration.md", "references/impeccable-integration.md", "workflows/10-design-taste-frontend.md"]:
    require(not (ROOT / rel).exists(), f"Retired external skill integration remains: {rel}")
for term in ["/website", "/ui-audit", "/harden", "/variants"]:
    require(term in skill, f"Native design alias missing: {term}")

engineering = (ROOT / "references/native-engineering.md").read_text(encoding="utf-8")
for term in ["No external skill", "Red → Green → Refactor", "not valid Red", "root-cause", "self-review", "fresh verification", "no automatic merge", "trivial non-behavioral"]:
    require(term.lower() in engineering.lower(), f"Native engineering safeguard missing: {term}")
for term in ["/debug", "/tdd", "/code-review", "/verify"]:
    require(term in skill, f"Native engineering alias missing: {term}")
engineering_evals = (ROOT / "evals/engineering-evals.md").read_text(encoding="utf-8")
for number in range(1, 15):
    require(f"ENG-{number:02}" in engineering_evals, f"Missing engineering evaluation ENG-{number:02}")
require(bool(re.fullmatch(r"\d+\.\d+\.\d+", version)), "Version mismatch")

# Modular HTML delivery contract
for filename in ["01-requirements.md", "02-evidence.md", "03-design.md", "04-build-html.md", "05-verify.md", "06-deliver.md"]:
    require(f"modules/{filename}" in skill, f"Module not routed: {filename}")
build = (ROOT / "modules/04-build-html.md").read_text(encoding="utf-8")
for term in ["site/index.html", "local", "vanilla JavaScript", "No dead controls", "requirement", "test", "existing approved", "Do not stop"]:
    require(term.lower() in build.lower(), f"HTML build contract missing: {term}")
require(len(list(ROOT.rglob("SKILL.md"))) == 1, "Expected one master skill")
require("conditional" in skill.lower(), "Evidence must be conditional")
require("read-only" in skill.lower(), "Read-only scope missing")
for number in range(1, 13):
    require(f"HTML-{number:02}" in (ROOT / "evals/modular-html-evals.md").read_text(encoding="utf-8"), f"HTML evaluation missing: {number}")

# Ensure all relative Markdown links in the new workflow/reference/template folders resolve.
link_pattern = re.compile(r"\[[^\]]+\]\(([^)]+\.md)(?:#[^)]*)?\)")
for folder in ["modules", "workflows", "references", "templates", "starter", "domains", "business-modules"]:
    for md in (ROOT / folder).rglob("*.md"):
        text = md.read_text(encoding="utf-8", errors="replace")
        for target in link_pattern.findall(text):
            if target.startswith(("http://", "https://", "mailto:")):
                continue
            resolved = (md.parent / target).resolve()
            require(resolved.exists(), f"Broken Markdown link in {md.relative_to(ROOT)}: {target}")

pack_check = subprocess.run([sys.executable, str(ROOT / "scripts/select_packs.py"), "check"], capture_output=True, text=True, cwd=ROOT)
require(pack_check.returncode == 0, "Domain catalogue structure failed: " + pack_check.stdout + pack_check.stderr)
require("references/domain-composition.md" in skill, "Missing selective domain composition routing")

require("references/project-intelligence.md" in skill, "Missing native project intelligence routing")
require("No external skill calls" in skill, "Missing standalone skill guard")
require(not (ROOT / "vendor/graphify").exists(), "External Graphify implementation is not permitted")
# Structural gate only; prior comparison and release evidence require explicit maintainer invocation.
capability_check = subprocess.run([sys.executable, str(ROOT / "scripts/check_capabilities.py"), "--structure-only"], capture_output=True, text=True, cwd=ROOT)
require(capability_check.returncode == 0, "Capability structure check failed: " + capability_check.stdout + capability_check.stderr)
require("references/capability-preservation.md" in skill, "Missing skill maintenance gate routing")

if errors:
    print(f"FAIL: {len(errors)} issue(s) across {checks} checks")
    for error in errors:
        print(f"- {error}")
    sys.exit(1)
print(f"PASS: {checks} package/workflow checks; SKILL.md {len(skill.encode('utf-8'))} bytes")
