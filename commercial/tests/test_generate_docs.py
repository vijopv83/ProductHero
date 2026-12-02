import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "commercial" / "scripts" / "generate_commercial_docs.py"
SPEC = importlib.util.spec_from_file_location("generate_commercial_docs", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class GenerateCommercialDocsTests(unittest.TestCase):
    def test_missing_values_remain_explicit(self):
        docs = MODULE.render({"project_name": "Test Product", "version": "0.1"})
        self.assertEqual(len(docs), 4)
        self.assertIn("Not yet established", docs["problem-brief.md"])
        self.assertIn("No market size or share is inferred", docs["market-sizing.md"])
        self.assertIn("Stated interest alone is not willingness-to-pay evidence", docs["pricing-analysis.md"])

    def test_known_inputs_are_rendered(self):
        docs = MODULE.render({
            "project_name": "Branch Audit SaaS",
            "problem": {"target_segment": "NBFCs", "problem_statement": "Audit evidence is fragmented"},
            "viability": {"recommendation": "validation_required"},
        })
        self.assertIn("NBFCs", docs["problem-brief.md"])
        self.assertIn("Audit evidence is fragmented", docs["business-case.md"])
        self.assertIn("validation_required", docs["business-case.md"])


if __name__ == "__main__":
    unittest.main()
