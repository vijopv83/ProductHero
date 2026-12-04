import copy,json,sys,tempfile,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from project_planning import plan,compare_plans,artifacts
from artifact_engine import generate,verify
class PlanningTests(unittest.TestCase):
    def setUp(self):
        self.doc=json.loads((ROOT/"templates/artifacts/product.example.json").read_text())
    def test_known_schedule_and_budget(self):
        p=plan(self.doc);s={r["id"]:r for r in p["schedule"]}
        self.assertEqual(p["dependency_only_cpm_workdays"],3)
        self.assertEqual(p["workdays"],4)
        self.assertEqual(p["finish"],"2027-01-08")
        self.assertEqual(p["effort_hours"],32)
        self.assertEqual(p["budget_minor"],3278000)
        self.assertEqual(s["TASK-002"]["start"],"2027-01-07")
        self.assertEqual(s["TASK-004"]["start"],"2027-01-08")
        self.assertEqual(p["feature_gaps"],[])
        self.assertEqual(p["test_gaps"],[])
        for r in p["resource_usage"]:
            self.assertLessEqual(r["hours"],r["capacity_hours"])
            self.assertNotEqual(r["date"],"2027-01-06")
    def test_cycle_and_unknown(self):
        self.doc["planning"]["tasks"][0]["depends_on"]=["TASK-003"]
        with self.assertRaisesRegex(ValueError,"Circular"):plan(self.doc)
    def test_missing_estimate(self):
        del self.doc["planning"]["tasks"][0]["hours"]
        with self.assertRaises(ValueError):plan(self.doc)
    def test_explicit_actuals(self):
        self.doc["planning"]["tasks"][0]["actual"]={"hours":5,"percent_complete":25,"as_of":"2027-01-04","evidence_ref":"synthetic timesheet"}
        p=plan(self.doc)
        self.assertEqual(p["actual_hours_reported"],5)
        self.assertEqual(p["actuals_reported"],1)
        tracking={r["task"]:r for r in p["actual_tracking"]}
        self.assertEqual(tracking["TASK-001"]["actual_hours_minus_total_plan"],-11)
        self.assertIsNone(tracking["TASK-002"]["actual_hours"])
    def test_reforecast(self):
        d=copy.deepcopy(self.doc);d["version"]="1.0.1";d["planning"]["tasks"][0]["hours"]=24
        p=compare_plans(self.doc,d)
        self.assertEqual(p["effort_delta_hours"],8)
        self.assertEqual(p["workday_delta"],1)
        self.assertIn("TASK-002",p["affected_schedule"])
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"delivery";generate(d,"project-management",out,self.doc)
            self.assertEqual(verify(out,d)["status"],"PASSED")
            self.assertTrue((out/"planning-change-impact.json").is_file())
    def test_missing_plan_and_coverage(self):
        d=copy.deepcopy(self.doc);del d["planning"]
        self.assertEqual(json.loads(artifacts(d)["planning-status.json"])["status"],"BLOCKED")
        self.doc["planning"]["tasks"][2]["tests"]=[]
        self.assertEqual(plan(self.doc)["test_gaps"],["TC-001"])
    def test_serialized_canonical_same_artifacts(self):
        self.doc["planning"]["tasks"][0]["actual"]={"hours":5,"percent_complete":25,"as_of":"2027-01-04","evidence_ref":"synthetic timesheet"}
        reloaded=json.loads(json.dumps(self.doc,sort_keys=True))
        self.assertEqual(artifacts(self.doc),artifacts(reloaded))
    def test_removed_task_rejected(self):
        d=copy.deepcopy(self.doc);d["planning"]["tasks"].pop()
        with self.assertRaisesRegex(ValueError,"Do not delete"):compare_plans(self.doc,d)
    def test_invalid_resource_or_approval(self):
        d=copy.deepcopy(self.doc);d["planning"]["resources"][0]["hours_per_workday"]=0
        with self.assertRaises(ValueError):plan(d)
        self.doc["planning"]["status"]="approved"
        with self.assertRaises(ValueError):plan(self.doc)
if __name__=="__main__":unittest.main()
