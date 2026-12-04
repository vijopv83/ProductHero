#!/usr/bin/env python3
"""Actual compiled daisyUI export and browser parity on the synthetic scaffold."""
import json
import sys
from pathlib import Path
import tempfile
import zipfile
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"))
from scaffold import scaffold
from standalone_delivery import build
from verify_standalone import verify

def step(action,selector,value=None,**kw):
    return {"action":action,"selector":selector,**({} if value is None else {"value":value}),**kw}

def main(out):
    with tempfile.TemporaryDirectory(prefix="ph-standalone-fixture-") as tmp:
        entry=scaffold(Path(tmp)/"product")
        site=entry.parent
        (site/"assets/logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="16" height="16"><rect width="16" height="16" fill="#173b69"/></svg>')
        source=entry.read_text()
        entry.write_text(source.replace('<h1>Workflow starter</h1>','<h1 id="compile-proof" class="p-[17px]">Workflow starter</h1><img id="embedded-logo" alt="Synthetic logo" width="16" height="16" src="assets/logo.svg">'))
        record=build(site,out,"synthetic-demo-1",{"assets/logo.svg":{"license":"Original synthetic fixture; MIT","redistribute":True}},pages=True,public_synthetic=True)
        assert entry.read_text().find('src="assets/logo.svg"')>=0
        assert b"17px" in (out/"modular/assets/daisyui.css").read_bytes()
        assert "data:image/svg+xml;base64," in (out/"standalone.html").read_text()
        with zipfile.ZipFile(out/"pages.zip") as z:
            assert set(z.namelist())=={"index.html",".nojekyll","LICENSES.txt"}
            assert z.read("index.html")== (out/"standalone.html").read_bytes()
        plan={"cases":[
          {"id":"maker-checker-reset-and-download","observe":["#compile-proof","#embedded-logo","#detail-state","#all-count","#pending-count","#theme","#feedback"],"steps":[
            step("expect_style","#compile-proof","17px",property="padding-top"),step("expect_image","#embedded-logo"),
            step("click","button[aria-label='Open REQ-001']"),step("expect_disabled","#approve"),
            step("click","#submit"),step("expect_text","#detail-state","Submitted"),
            step("select","#role","checker"),step("click","#return"),step("fill","#reason","Correction"),
            step("click","#return"),step("expect_text","#detail-state","Returned"),
            step("select","#theme","dark"),step("expect_text","#detail-state","Returned"),
            step("select","#theme","mono"),step("expect_text","#detail-state","Returned"),
            step("click","#reset-demo-now"),step("click","button[aria-label='Open REQ-001']"),step("expect_text","#detail-state","Draft"),
            step("download","#export",contains="REQ-001")]},
          {"id":"responsive-keyboard","viewport":{"width":360,"height":800},"observe":["#compile-proof","#embedded-logo","#tab-context","#context-panel","#theme"],"steps":[
            step("fill","input[type=search]","not present"),step("expect_visible","text=No matching records"),
            step("press","#tab-decision","ArrowRight"),step("expect_visible","#context-panel"),
            step("select","#theme","dark"),step("expect_visible","#context-panel")]}]}
        (out/"parity-plan.json").write_text(json.dumps(plan,indent=2))
        return verify(out,plan,out/"verification-report.json")["status"]=="PASSED"
if __name__=="__main__":sys.exit(0 if main(Path(sys.argv[1])) else 1)
