"""Deterministic gate regression tests; these do not establish agent behavior."""
from copy import deepcopy
import importlib.util
from pathlib import Path
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("check_capabilities", Path(__file__).resolve().parents[1] / "scripts/check_capabilities.py")
gate = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(gate)

class CapabilityGateTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        (self.root / "VERSION").write_text("2.0.0")
        (self.root / "source.md").write_text("required behavior")
        (self.root / "eval.md").write_text("P-CAP-001")
        self.cap = {"id":"CAP-001", "name":"Example", "module":"build",
                    "contract":"Preserve behavior", "state":"active",
                    "sources":[{"path":"source.md","anchors":["required behavior"]}],
                    "scenario":{"path":"eval.md","id":"P-CAP-001"}}
        self.registry = {"schema":1,"version":"2.0.0","capabilities":[deepcopy(self.cap)]}
        self.review = {"schema":1,"version":"2.0.0","baseline_version":"1.0.0",
                       "baseline_ref":"a"*40,"records":[{"id":"CAP-001","disposition":"retained",
                       "rationale":"Same obligation","result":"NOT RUN","fingerprint":None,"evidence":[]}]}
        self.base = {"schema":1,"version":"1.0.0","capabilities":[deepcopy(self.cap)]}
    def check(self, **kwargs):
        return gate.check(self.root, self.registry, self.review, self.base, **kwargs)
    def test_pending_structure_is_not_release(self):
        self.assertEqual([], self.check())
        self.assertTrue(any("not PASSED" in x for x in self.check(release=True,fingerprint="b"*64)))
    def test_deleted_id_fails_even_if_review_deleted(self):
        self.registry["capabilities"].clear()
        self.review["records"].clear()
        self.assertTrue(any("Missing prior IDs" in x for x in self.check()))
    def test_retained_contract_change_fails(self):
        self.registry["capabilities"][0]["contract"]="Different behavior"
        self.assertTrue(any("retained contract changed" in x for x in self.check()))
    def test_improvement_requires_prior_contract(self):
        self.review["records"][0]["disposition"]="improved"
        self.assertTrue(any("prior acceptance" in x for x in self.check()))
    def test_equivalent_requires_prior_contract(self):
        self.review["records"][0]["disposition"]="equivalent"
        self.assertTrue(any("prior acceptance" in x for x in self.check()))
    def test_unapproved_retirement_fails(self):
        self.registry["capabilities"][0]["state"]="retired"
        row=self.review["records"][0]
        row.update(disposition="retired",previous_contract=self.cap["contract"])
        self.assertTrue(any("owner approval" in x for x in self.check()))
        approval={"schema":1,"baseline_ref":"a"*40,"candidate_version":"2.0.0",
                  "retirements":[{"id":"CAP-001","reason":row["rationale"],"owner":"fixture owner","approval_ref":"fixture decision"}]}
        self.assertEqual([],self.check(approvals=approval))
    def test_missing_anchor_fails(self):
        (self.root / "source.md").write_text("unrelated")
        self.assertTrue(any("missing source anchor" in x for x in self.check()))
    def test_missing_scenario_fails(self):
        (self.root / "eval.md").write_text("unrelated")
        self.assertTrue(any("missing scenario" in x for x in self.check()))
    def test_duplicate_ids_rejected(self):
        self.registry["capabilities"].append(deepcopy(self.cap))
        with self.assertRaises(ValueError):
            self.check()
    def test_stale_evidence_rejected(self):
        folder=self.root/"capabilities/evidence"
        folder.mkdir(parents=True)
        (folder/"fixture.md").write_text("Synthetic unit-test fixture; not actual evidence")
        row=self.review["records"][0]
        row.update(result="PASSED",fingerprint="a"*64,evidence=["capabilities/evidence/fixture.md"])
        self.assertTrue(any("stale" in x for x in self.check(release=True,fingerprint="b"*64)))
        row["fingerprint"]="b"*64
        self.assertEqual([], self.check(release=True,fingerprint="b"*64))
    def test_bootstrap_approval_bound_to_inventory_digest(self):
        approval={"schema":1,"baseline_ref":"a"*40,"candidate_version":"2.0.0",
                  "bootstrap_approved":True,"owner":"fixture owner","approval_ref":"fixture decision",
                  "bootstrap_sha256":"c"*64}
        errors=self.check(release=True,fingerprint="b"*64,approvals=approval,
                          bootstrap=True,bootstrap_digest="d"*64)
        self.assertTrue(any("exact SHA-256" in x for x in errors))
        errors=self.check(release=True,fingerprint="b"*64,approvals=approval,
                          bootstrap=True,bootstrap_digest="c"*64)
        self.assertFalse(any("Bootstrap inventory" in x for x in errors))
    def test_path_traversal_rejected(self):
        self.registry["capabilities"][0]["sources"][0]["path"]="../source.md"
        self.assertTrue(any("Unsafe path" in x for x in self.check()))
    def test_added_id_cannot_replace_existing(self):
        self.review["records"][0]["disposition"]="added"
        self.assertTrue(any("invalid added" in x for x in self.check()))

if __name__ == "__main__":
    unittest.main()
