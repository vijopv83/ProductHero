import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

class WorkflowPackageTests(unittest.TestCase):
    def read(self, rel):
        return (ROOT / rel).read_text(encoding="utf-8")

    def test_package_validator_passes(self):
        result = subprocess.run(
            [sys.executable, str(ROOT / "scripts/validate_skill_package.py")],
            capture_output=True, text=True, cwd=ROOT
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)

    def test_master_skill_is_progressively_disclosed(self):
        skill = self.read("SKILL.md")
        self.assertLessEqual(len(skill.encode("utf-8")), 15000)
        self.assertIn("Load only relevant context", skill)
        self.assertIn("Read only what the current task requires", skill)

    def test_experiment_and_walkthrough_are_separate(self):
        text = self.read("workflows/04-prototype-experiment.md")
        self.assertIn("throwaway learning artifact", text)
        self.assertIn("durable stakeholder walkthrough", text)
        self.assertIn("do not merge", text.lower())

    def test_research_is_bounded_and_non_recursive(self):
        text = self.read("workflows/03-research.md").lower()
        self.assertIn("stop condition", text)
        self.assertIn("one delegation level", text)
        self.assertIn("must not spawn more workers", text)
        self.assertIn("review/expiry trigger", text)

    def test_wayfinder_is_decision_only(self):
        text = self.read("workflows/02-wayfinder.md").lower()
        self.assertIn("planning-only", text)
        self.assertIn("not an implementation story", text)
        self.assertIn("fog", text)
        self.assertIn("out of scope", text)

    def test_handoff_redacts_and_links(self):
        text = self.read("workflows/06-handoff.md").lower()
        self.assertIn("redact", text)
        self.assertIn("canonical", text)
        self.assertIn("exact next action", text)

    def test_questionnaire_is_atomic(self):
        text = self.read("workflows/05-to-questionnaire.md").lower()
        self.assertIn("one recipient", text)
        self.assertIn("one idea per question", text)
        self.assertIn("unknown", text)

    def test_learning_is_evidence_and_practice_based(self):
        text = self.read("workflows/07-teach.md").lower()
        self.assertIn("high-trust primary sources", text)
        self.assertIn("retrieval questions", text)
        self.assertIn("learning-records", text)
        self.assertIn("do not claim mastery", text)

    def test_wait_what_is_user_controlled(self):
        text = self.read("workflows/08-wait-what.md").lower()
        self.assertIn("user-invoked only", text)
        self.assertIn("missing premise", text)

    def test_agent_docs_review_preserves_behavior(self):
        text = self.read("workflows/09-writing-for-agents.md").lower()
        self.assertIn("no-op test", text)
        self.assertIn("progressive disclosure", text)
        self.assertIn("no required capability, safety rule or acceptance condition has been removed", text)

    def test_taste_skill_routes_public_sites_and_protects_internal_apps(self):
        workflow = self.read("workflows/10-design-taste-frontend.md").lower()
        bridge = self.read(".agents/skills/design-taste-frontend/SKILL.md")
        self.assertIn("public-facing", workflow)
        self.assertIn("internal operational", workflow)
        self.assertIn("vendor/taste-skill/skills/taste-skill/SKILL.md", bridge)
        self.assertIn("do not apply", workflow)

    def test_hallmark_scope_and_preservation(self):
        reference = self.read("references/hallmark-integration.md")
        for term in ["--scope app", "--scope component", "audit-only", "NOT RUN", "no changes to product source", "Select one generator"]:
            self.assertIn(term, reference)
        self.assertIn("/hallmark", self.read("SKILL.md"))
        for case in range(1, 10):
            self.assertIn(f"HM-{case:02}", self.read("evals/design-skill-evals.md"))

    def test_impeccable_scope_and_evidence(self):
        reference = self.read("references/impeccable-integration.md")
        for term in ["Operate", "Read-only", "NOT RUN/BLOCKED", "--no-hooks", "DO_NOT_TRACK", "exit 1", "exit 2", "One implementation generator"]:
            self.assertIn(term, reference)
        self.assertIn("/impeccable", self.read("SKILL.md"))
        for case in range(1, 11):
            self.assertIn(f"IMP-{case:02}", self.read("evals/design-skill-evals.md"))

    def test_evaluation_cases_cover_all_nine_patterns(self):
        text = self.read("evals/aihero-workflow-evals.md")
        for case in [f"AH-{i:02d}" for i in range(1, 13)]:
            self.assertIn(case, text)

if __name__ == "__main__":
    unittest.main()
