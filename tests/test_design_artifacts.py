import copy,json,sys,unittest,tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from design_artifacts import generate,contrast
from artifact_engine import generate as build,verify
class DesignArtifactsTests(unittest.TestCase):
    def setUp(self):self.doc=json.loads((ROOT/"templates/artifacts/product.example.json").read_text())
    def test_generation(self):
        a=generate(self.doc);r=json.loads(a["design-review.json"])
        self.assertEqual(r["status"],"STRUCTURALLY_MAPPED")
        self.assertEqual(len(r["contrast_checks"]),18)
        self.assertEqual(r["rendered_review"],"NOT RUN")
        self.assertEqual(a,generate(json.loads(json.dumps(self.doc,sort_keys=True))))
    def test_gap_and_bad_contrast(self):
        self.doc["design"]["screens"][0]["states"].pop("error")
        self.doc["design"]["themes"]["light"]["muted"]="#FFFFFF"
        r=json.loads(generate(self.doc)["design-review.json"])
        self.assertEqual(r["status"],"GAPS")
        self.assertTrue(r["state_gaps"])
        self.assertTrue(any(x["status"]=="FAILED" for x in r["contrast_checks"]))
    def test_invalid(self):
        self.doc["design"]["themes"]["mono"]["accent"]="#FF0000"
        with self.assertRaises(ValueError):generate(self.doc)
    def test_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            out=Path(tmp)/"result";build(self.doc,"developer",out);self.assertEqual(verify(out,self.doc)["status"],"PASSED")
            self.assertTrue((out/"design-preview.html").is_file())
    def test_missing(self):
        del self.doc["design"];self.assertEqual(json.loads(generate(self.doc)["design-status.json"])["status"],"BLOCKED")
if __name__=="__main__":unittest.main()
