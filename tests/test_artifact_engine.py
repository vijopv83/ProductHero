import copy,json,sys,tempfile,unittest,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from artifact_engine import index,trace,compare,generate,verify,package,sha
class ArtifactEngineTests(unittest.TestCase):
    def setUp(self):
        self.doc=json.loads((ROOT/"templates/artifacts/product.example.json").read_text())
        self.tmp=tempfile.TemporaryDirectory();self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
    def test_trace(self):
        rows,gaps,orphans=trace(self.doc)
        self.assertEqual((len(rows),gaps,orphans),(2,[],[]))
        self.doc["tests"].pop()
        self.assertEqual(trace(self.doc)[1],["REQ-002"])
    def test_broken_and_duplicate(self):
        for kind,change in [("features",lambda d:d["features"][0]["screens"].append("UI-999")),("requirements",lambda d:d["requirements"].append(d["requirements"][0]))]:
            d=copy.deepcopy(self.doc);change(d)
            with self.assertRaises(ValueError):index(d)
    def test_proposed_not_approved(self):
        self.doc["features"][0].update(status="approved",approval_ref="synthetic decision")
        with self.assertRaises(ValueError):index(self.doc)
    def test_false_execution(self):
        self.doc["tests"][0]["result"]="PASSED"
        with self.assertRaises(ValueError):index(self.doc)
    def test_modes_and_drift(self):
        for mode in ["experiment","client-demo","mvp","developer","qa","project-management","complete"]:
            out=self.root/mode;generate(self.doc,mode,out);self.assertEqual(verify(out,self.doc)["status"],"PASSED")
        self.assertTrue((self.root/"complete/implementation.md").is_file())
        p=self.root/"complete/prd.md";p.write_text("tampered")
        with self.assertRaises(ValueError):verify(self.root/"complete",self.doc)
    def test_version_change_impact(self):
        d=copy.deepcopy(self.doc);d["rules"][0]["text"]+=" Revised."
        with self.assertRaises(ValueError):compare(self.doc,d)
        d["version"]="1.0.1"
        self.assertIn("TC-002",compare(self.doc,d)["impacted_candidates"])
        out=self.root/"delta";generate(d,"complete",out,self.doc);verify(out,d)
        d["tests"].pop()
        with self.assertRaises(ValueError):compare(self.doc,d)
    def test_retirement_and_metadata(self):
        d=copy.deepcopy(self.doc);d["tests"][0]["status"]="retired";d["version"]="1.0.1"
        with self.assertRaises(ValueError):compare(self.doc,d)
        d["tests"][0]["retirement_approval_ref"]="synthetic reviewer decision"
        self.assertEqual(compare(self.doc,d)["retired"],["TC-001"])
        d=copy.deepcopy(self.doc);d["objective"]+=" Changed."
        with self.assertRaises(ValueError):compare(self.doc,d)
    def test_private_zip(self):
        out=self.root/"artifacts";generate(self.doc,"complete",out)
        p=self.root/"prototype.html";p.write_text("<p>Synthetic</p>")
        attachments=[{"path":"prototype.html","sha256":sha(p.read_bytes()),"approved_private_delivery":True,"approval_ref":"synthetic test"}]
        dest=self.root/"delivery.zip";package(out,dest,attachments,self.root)
        with zipfile.ZipFile(dest) as z:
            self.assertIn("product/prototype.html",z.namelist())
            self.assertIn("delivery-manifest.json",z.namelist())
        p.write_text("changed")
        with self.assertRaises(ValueError):package(out,self.root/"changed.zip",attachments,self.root)
if __name__=="__main__":unittest.main()
