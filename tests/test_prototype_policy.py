"""Policy controls: native validation and actual browser CSSOM negative cases."""
import copy,json,sys,unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1];sys.path.insert(0,str(ROOT/"scripts"))
from prototype_policy import validate,expand,inspect_classes,aggregate
class PolicyTests(unittest.TestCase):
    def setUp(self):
        self.plan=json.loads((ROOT/"examples/aurelia-studio/prototype-policy.json").read_text())
    def test_plan_and_expansion(self):
        out=expand(self.plan);self.assertEqual(len(out["cases"]),15)
        self.assertEqual({x["policy_theme"] for x in out["cases"]},{"light","dark","mono"})
    def test_missing_identity_and_theme(self):
        d=copy.deepcopy(self.plan);del d["policy"]["identity"]["computed"]["dark"]
        with self.assertRaises(ValueError):validate(d)
        d=copy.deepcopy(self.plan);d["cases"]=[c for c in d["cases"] if not c.get("theme_switch")]
        with self.assertRaises(ValueError):validate(d)
    def test_no_daisy_exemption(self):
        d=copy.deepcopy(self.plan);d["policy"]["nonstyling_hooks"]["btn"]="not allowed"
        with self.assertRaises(ValueError):validate(d)
    def test_aggregate_detects_state_and_component_drift(self):
        def lane(text,style):
            return {"lane":"modular-http","status":"PASSED","observations":{"#value":[{"text":text}]},"downloads":[],"policy_observation":{"components":[{"id":"common-button","values":{"fontSize":style}}]}}
        result={"cases":[{"id":"a--light","lanes":[lane("A","16px")]},{"id":"a--dark","lanes":[lane("B","16px")]},{"id":"b--light","lanes":[lane("A","18px")]}]}
        evidence=aggregate(result,self.plan["policy"])
        self.assertEqual(evidence["status"],"FAILED")
        self.assertTrue(any("Theme functional" in x for x in evidence["problems"]))
        self.assertTrue(any("Cross-case component" in x for x in evidence["problems"]))
    @unittest.skipUnless(__import__("os").environ.get("PH_POLICY_BROWSER")=="1","Dedicated policy browser job")
    def test_browser_inventory(self):
        from playwright.sync_api import sync_playwright
        with sync_playwright() as pw:
            b=pw.chromium.launch()
            try:
                page=b.new_page()
                page.set_content(r'<style>.btn{color:red}.hover\:demo:hover{color:blue}@media(min-width:1px){.nested{color:green}}</style><button class="btn hover:demo nested missing hook">X</button>')
                pol={"daisy_classes":["btn"],"dynamic_classes":["future-missing"],"nonstyling_hooks":{"hook":"JS event hook"}}
                result=inspect_classes(page,pol,"standalone-file-offline","assets/daisyui.css")
                self.assertEqual(result["missing"],["future-missing","missing"])
                result=inspect_classes(page,pol,"modular-http","assets/daisyui.css")
                self.assertEqual(result["missing_compiled_daisy"],["btn"])
            finally:b.close()
if __name__=="__main__":unittest.main()
