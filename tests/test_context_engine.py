import json
from pathlib import Path
import subprocess
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import context_engine as c

class ContextEngineTests(unittest.TestCase):
    def test_stage_and_deduplication(self):
        p = c.plan("standard", "improve", "build", ["ui", "ui"])
        paths = [r["path"] for r in p["references"]]
        self.assertEqual(len(paths), len(set(paths)))
        self.assertIn("modules/04-build-html.md", paths)
        self.assertNotIn("modules/01-requirements.md", paths)
        self.assertIn("references/ui-ux/lifecycle.md", paths)
        self.assertEqual(["verify", "deliver"], p["remaining_stages"])

    def test_budget_never_removes_mandatory(self):
        p = c.plan("comprehensive", "build", "build", budget=1)
        self.assertEqual("OVER_ESTIMATE", p["budget_status"])
        self.assertIn("references/prototype-build-policy.md", [r["path"] for r in p["references"]])
        self.assertIn("references/ui-ux/execution.md", [r["path"] for r in p["references"]])

    def test_invalid_routes(self):
        for mode,intent,stage in [("quick","build","build"),("quick","maintenance",None),
                                  ("standard","audit","build"),("standard","import","build")]:
            with self.assertRaises(ValueError):
                c.plan(mode,intent,stage)
        self.assertIn("references/capability-preservation.md",
                      [x["path"] for x in c.plan("maintenance","maintenance")["references"]])

    def test_catalogue_exact_ids(self):
        for path, cid in [("capabilities/registry.json","CAP-042"),
                          ("references/ui-ux/audit-catalog.json","UI-01-01")]:
            self.assertEqual(cid, json.loads(c.records(ROOT,path,[cid]))[0]["id"])
        with self.assertRaises(ValueError):
            c.records(ROOT,"capabilities/registry.json",["CAP-9999"])

    def test_sections_and_paths(self):
        text = "# Title\n## One\na\n### Child\nb\n## Two\nc\n"
        self.assertEqual("## One\na\n### Child\nb\n", c.section(text,"One"))
        for path in ["../SKILL.md","/etc/passwd","capabilities/evidence/README.md","examples/aurelia-studio/product.json"]:
            with self.assertRaises(ValueError):
                c.read(ROOT,path)
        with self.assertRaises(ValueError):
            c.section("## X\n## X\n","X")

    def test_output_budget(self):
        r = subprocess.run([sys.executable,str(ROOT/"scripts/context_engine.py"),"records",
                            "capabilities/registry.json","CAP-042","--max-bytes","1"],capture_output=True,text=True)
        self.assertEqual(2,r.returncode)
        self.assertEqual("",r.stdout)

    def test_benchmark(self):
        row = {"task":"test","model":"fixture","fixture_sha256":"fixture","source":"synthetic test",
               "baseline_input_tokens":100,"candidate_input_tokens":60,"acceptance_passed":False}
        out = c.compare([row])
        self.assertEqual(40,out["weighted_reduction_pct"])
        self.assertFalse(out["all_acceptance_passed"])
        with self.assertRaises(ValueError):
            c.compare([dict(row,baseline_input_tokens=0)])

    def test_master_budget(self):
        self.assertLessEqual((ROOT/"SKILL.md").stat().st_size,6300)

    def test_quick_starting_sections(self):
        p = c.plan("quick","improve","build")
        self.assertLess(p["estimated_starting_tokens"],p["estimated_full_read_tokens"])
        paths = {x["path"]:x for x in p["references"]}
        self.assertIn("Preserve, remediate, retest", paths["references/ui-ux/lifecycle.md"]["starting_sections"])

    def test_checkpoint_stale_and_dirty(self):
        rev = "a"*40
        refs = c.plan("quick","improve","build")["references"]
        doc = {"schema":1,"source_revision":rev,"dirty_state":"clean","reference_hashes":refs}
        self.assertEqual("MATCHED_REFERENCES",c.checkpoint_status(doc,rev,"clean")["status"])
        self.assertEqual("REVALIDATE",c.checkpoint_status(doc,"b"*40,"clean")["status"])
        self.assertEqual("REVALIDATE",c.checkpoint_status(doc,rev,"dirty")["status"])
        refs[0]["sha256"] = "0"*64
        self.assertEqual("REVALIDATE",c.checkpoint_status(doc,rev,"clean")["status"])
