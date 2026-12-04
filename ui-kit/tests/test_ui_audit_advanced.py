"""Executable valid/defective fixtures and controlled before/after retest."""
import hashlib,json,sys,tempfile,unittest
from pathlib import Path
from http.server import SimpleHTTPRequestHandler,ThreadingHTTPServer
from functools import partial
from threading import Thread
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"))
from ui_audit_browser import capture
from ui_visual_diff import compare

VALID='''<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><body style="color:#111;background:#fff"><main><h1>Review</h1><button id="role" onclick="document.querySelector('#approve').hidden=false;document.querySelector('#role').textContent='Reviewer'">Switch to reviewer</button><button id="approve" hidden onclick="document.querySelector('#state').textContent='Approved'">Approve</button><p id="state">Pending</p><p class="amount" data-minor="100">100</p><p class="amount" data-minor="250">250</p><p id="total" data-minor="350">350</p><button id="toggle" onclick="document.querySelector('#details').hidden=!document.querySelector('#details').hidden">Toggle details</button><p id="details" hidden>Details</p><button id="save" style="font-size:16px">Save</button><a href="#state">Status</a></main></body></html>'''
def steps():
    return [{"action":"expect_hidden","selector":"#approve"},{"action":"click","selector":"#role"},{"action":"expect_visible","selector":"#approve"},{"action":"press","selector":"#approve","value":"Enter"},{"action":"expect_focus","selector":"#approve"},{"action":"expect_text","selector":"#state","value":"Approved"},{"action":"expect_sum","selector":".amount","total":"#total","attribute":"data-minor"}]
def codes(case):
    return {i["code"] for i in case.get("result",{}).get("issues",[])+case.get("advanced",{}).get("issues",[])}
class AdvancedAudit(unittest.TestCase):
    def test_seeded_retest_visual_and_workflow(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);site=root/"site";site.mkdir()
            (site/"valid.html").write_text(VALID,encoding="utf-8")
            defect=VALID.replace('font-size:16px','font-size:24px').replace('>Save</button>','></button>').replace('href="#state"','href="#missing"').replace('</main>','<div style="width:700px">Wide</div><p style="color:#eee">Low contrast</p><p id="state">Duplicate</p><button style="width:18px;white-space:nowrap;overflow:hidden">Clipped button content</button></main>')
            (site/"review.html").write_text(defect,encoding="utf-8")
            (site/"wrong.html").write_text(VALID.replace('data-minor="350"','data-minor="349"'),encoding="utf-8")
            (site/"denied.html").write_text(VALID.replace('id="approve" hidden','id="approve"'),encoding="utf-8")
            server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(site)));thread=Thread(target=server.serve_forever,daemon=True);thread.start()
            try:
                def case(id,file,actions=None):
                    return {"id":id,"url":f"http://127.0.0.1:{server.server_port}/{file}.html","width":360,"height":800,"context":"same synthetic light fixture","steps":actions or [],"ax_tree":True,"style_groups":[{"id":"primary","context":"same component light normal","selector":"#save","properties":["fontSize"]}]}
                valid=case("valid","valid",steps())
                valid["repeat"]={"cycles":3,"steps":[{"action":"click","selector":"#toggle"},{"action":"expect_visible","selector":"#details"},{"action":"click","selector":"#toggle"},{"action":"expect_hidden","selector":"#details"}]}
                plan={"schema":1,"revision":"before","cases":[valid,case("review","review"),case("wrong","wrong",steps()),case("denied","denied",[{"action":"expect_hidden","selector":"#approve"}])]}
                a=capture(plan,root/"before")
                good,bad,wrong,denied=a["cases"]
                self.assertEqual("OBSERVED",good["status"])
                self.assertEqual(set(),codes(good))
                self.assertEqual(3,good["advanced"]["metrics"]["repeat"]["cycles"])
                self.assertIsInstance(good["advanced"]["metrics"]["repeat"]["heap_delta"],(int,float))
                expected={"PAGE_OVERFLOW","NAME_CANDIDATE","CONTRAST_CANDIDATE","MISSING_ANCHOR","DUPLICATE_ID","CLIPPED_CONTROL_CANDIDATE","AX_NAME_CANDIDATE"}
                self.assertEqual("OBSERVED",bad["status"]);self.assertTrue(expected<=codes(bad),codes(bad))
                self.assertEqual("FAILED",wrong["status"]);self.assertIn("Reconciliation mismatch",wrong["reason"])
                self.assertEqual("FAILED",denied["status"])
                self.assertEqual("DIFFERENT",a["style_comparison"][0]["status"])
                # Authorized synthetic fixture correction only; no generic production auto-patch.
                (site/"review.html").write_text(VALID,encoding="utf-8")
                b=capture({**plan,"revision":"after","cases":plan["cases"][:2]},root/"after")
                self.assertEqual("OBSERVED",b["cases"][1]["status"]);self.assertEqual(set(),codes(b["cases"][1]))
                self.assertEqual("CONSISTENT",b["style_comparison"][0]["status"])
                result=compare(root/"before/visual-manifest.json",root/"after/visual-manifest.json",root/"diff")
                changed=next(r for r in result["rows"] if r["id"]=="review")
                self.assertTrue(result["requires_review"]);self.assertGreater(changed["changed_pixels"],0)
                self.assertTrue((root/"diff"/changed["diff"]).is_file())
                same=compare(root/"after/visual-manifest.json",root/"after/visual-manifest.json",root/"same")
                self.assertFalse(same["requires_review"])
                baseline=(root/"before/review.png").read_bytes()
                manifest=json.loads((root/"before/visual-manifest.json").read_text())
                self.assertEqual(hashlib.sha256(baseline).hexdigest(),next(c for c in manifest["cases"] if c["id"]=="review")["sha256"])
                (root/"after/review.png").write_bytes(b"tampered")
                with self.assertRaisesRegex(ValueError,"hash mismatch"): compare(root/"before/visual-manifest.json",root/"after/visual-manifest.json",root/"tampered")
                print("Seeded scan classes detected:",len(expected),"/",len(expected),"; clean/corrected fixtures have zero scan candidates; 2 negative business assertions; 1 style comparison; pixel change and tamper detected.")
            finally: server.shutdown();server.server_close();thread.join()
if __name__=="__main__":unittest.main()
