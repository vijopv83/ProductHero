"""Build reproducible Aurelia deliverables, run actual checks, and generate evidence dashboard."""
import argparse,html,json,math,subprocess,sys,hashlib,zipfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/"scripts"))
from artifact_engine import generate,verify,load,encoded,package
from export_artifacts import export
from standalone_delivery import build
from verify_standalone import verify as parity_verify
from prototype_policy import expand
def commercial():
    a=load(HERE/"commercial-input.json");net=a["order_revenue_minor"];variable=sum(a["variable_costs_minor"].values());contribution=net-variable;after=contribution-a["acquisition_cost_minor"];fixed=a["monthly_fixed_cost_minor"]
    return {"inputs":a,"contribution_minor":contribution,"contribution_percent":round(100*contribution/net,2),"after_acquisition_minor":after,"break_even_orders":math.ceil(fixed/after) if after>0 else None,"scenarios":[{"orders":n,"revenue_minor":n*net,"contribution_after_acquisition_minus_fixed_minor":n*after-fixed} for n in a["order_volume_scenarios"]],"status":"ILLUSTRATIVE_NOT_APPROVED"}
def dashboard(out,rows,planning,commerce):
    esc=lambda v:html.escape(str(v))
    counts={s:sum(r["status"]==s for r in rows) for s in ("PASSED","FAILED","BLOCKED","NOT RUN")}
    summary=" | ".join(f"{k}: {v}" for k,v in counts.items())
    links=[("Mock HTML","mock/standalone.html"),("Requirements and design portal","docs/portal.html"),("Planning Gantt","docs/gantt.html"),("Design preview","docs/design-preview.html"),("Commercial model","commercial-report.json"),("Implementation prompt","docs/implementation.md"),("Offline parity evidence","mock/verification-report.json"),("Office export evidence","office/export-report.json")]
    nav="".join('<a href="'+href+'">'+esc(title)+'</a>' for title,href in links if (out/href).is_file())
    cards=[]
    for r in rows:
        details=esc(r.get("detail",""))
        cards.append('<article data-status="'+esc(r["status"])+'"><h3>'+esc(r["id"]+" · "+r["name"])+'</h3><strong>'+esc(r["status"])+'</strong><p>'+esc(r["scope"])+'</p><details><summary>Evidence / limitations</summary><pre>'+details+'</pre></details></article>')
    screenshots="".join('<figure><img loading="lazy" src="screenshots/'+p.name+'" alt="'+esc(p.stem)+'"><figcaption>'+esc(p.stem)+'</figcaption></figure>' for p in sorted((out/"screenshots").glob("*.png"))) if (out/"screenshots").exists() else ""
    p=planning;report='<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Aurelia quality dashboard</title><style>body{font:16px system-ui;background:#f8f5ef;color:#292522;max-width:1100px;margin:auto;padding:20px}article,section{background:white;border:1px solid #b5aa9c;border-radius:10px;padding:16px;margin:12px 0}h1,h2{font-family:Georgia,serif}nav{display:flex;gap:12px;flex-wrap:wrap}a{color:#6e4d24}pre{white-space:pre-wrap;overflow-wrap:anywhere}select{padding:8px}img{width:100%;border:1px solid #b5aa9c}figure{margin:15px 0}article[data-status=FAILED],article[data-status=BLOCKED]{border-left:5px solid #a62626}[hidden]{display:none}</style><h1>Aurelia Studio — quality evidence</h1><p>Synthetic lab only. No production or independent behavioral acceptance.</p><section><h2>Execution summary</h2><p>'+esc(summary)+'</p><p>Each row is a check group or individual API test; counts are not percentage coverage. Canonical test definitions stay NOT RUN; this report records separately executed evidence.</p></section><section><h2>Planning and commercial assumptions</h2><p>'+esc(f'{p.get("effort_hours","unknown")} forecast hours; finish {p.get("finish","unknown")}; budget minor units {p.get("budget_minor","unknown")}.')+'</p><p>'+esc(f'Contribution {commerce["contribution_percent"]}% before acquisition and fixed costs; illustrative break-even {commerce["break_even_orders"]} orders/month after acquisition assumption.')+'</p></section><nav>'+nav+'</nav><h2>Test evidence</h2><label>Filter result <select id="filter"><option>All</option><option>PASSED</option><option>FAILED</option><option>BLOCKED</option><option>NOT RUN</option></select></label>'+''.join(cards)+'<h2>Actual browser screenshots</h2>'+screenshots+'<script>document.getElementById("filter").addEventListener("change",e=>{for(const a of document.querySelectorAll("article"))a.hidden=e.target.value!=="All"&&a.dataset.status!==e.target.value})</script></html>'
    (out/"quality-dashboard.html").write_text(report,encoding="utf-8")
def main(out,skip_browser=False,skip_office=False):
    out=Path(out).resolve();out.mkdir(parents=False,exist_ok=False);rows=[];p={};commerce=commercial()
    (out/"commercial-report.json").write_bytes(encoded(commerce))
    def record(id,name,scope,status,detail):
        rows.append({"id":id,"name":name,"scope":scope,"status":status,"detail":str(detail)})
    def check(id,name,scope,fn):
        try:
            value=fn();record(id,name,scope,"PASSED",value);return value
        except Exception as e:record(id,name,scope,"FAILED",repr(e));return None
    def docs():
        d=load(HERE/"product.json");generate(d,"complete",out/"docs");return verify(out/"docs",d)
    if check("ART","Canonical artifacts","Derived content / hashes, not business approval",docs):
        p=load(out/"docs/project-plan.json")
        report=load(out/"docs/design-review.json")
        record("DES","Design contracts","Static contrast and state coverage", "PASSED" if report["status"]=="STRUCTURALLY_MAPPED" else "FAILED",report)
        if skip_office:record("OFFICE","Native exports","File readback","NOT RUN","Explicitly skipped")
        else:
            def office():
                data=export(out/"docs",out/"office",["docx","xlsx","pdf","pptx"])
                assert all(x["status"]=="CREATED_READBACK_PASSED" for x in data["formats"].values()),data
                return data
            check("OFFICE","Native exports","File generation and readback; layout review separate",office)
    if skip_browser:record("BUILD","Standalone build and parity","Compiled CSS, offline and HTTP","NOT RUN","Explicitly skipped browser/build")
    else:
        built=check("BUILD","Standalone compilation","Actual pinned daisyUI, local source, single file",lambda:build(HERE/"mock",out/"mock","aurelia-synthetic-1",{}))
        if built:
            try:
                result=parity_verify(out/"mock",expand(load(HERE/"prototype-policy.json")),out/"mock/verification-report.json")
                for case in result["cases"]:record(case["id"],"Prototype parity","HTTP versus offline file",case["status"],case)
                if result["status"]!="PASSED" and all(x["status"]=="PASSED" for x in result["cases"]):record("PARITY","Prototype parity runner","Browser execution",result["status"],result)
            except Exception as e:record("PARITY","Prototype parity runner","Browser execution","FAILED",repr(e))
        else:record("PARITY","Prototype parity runner","Browser execution","BLOCKED","Compilation failed")
    # Run each mapped backend test individually, collect genuine stdout/stderr.
    names=["catalogue","invalid_variants","authoritative_total","concurrent_last_unit","failure_replay_and_rollback","fulfilment_and_isolation","simulated_refund"]
    for n,name in enumerate(names,1):
        method=f"test_TC{n:03d}_{name}"
        try:
            proc=subprocess.run([sys.executable,"-m","unittest","-v","test_backend.CommerceTests."+method],cwd=HERE,capture_output=True,text=True,timeout=45)
            record(f"TC-{n:03d}",name.replace("_"," "),"Actual local HTTP + SQLite", "PASSED" if proc.returncode==0 else "FAILED",proc.stdout+proc.stderr)
        except subprocess.TimeoutExpired as e:record(f"TC-{n:03d}",name,"Actual local HTTP + SQLite","FAILED",str(e))
    if not skip_browser and (out/"mock/modular/index.html").is_file():
        try:
            proc=subprocess.run([sys.executable,str(HERE/"browser_test.py"),str(out/"mock/modular"),str(out/"screenshots")],capture_output=True,text=True,timeout=120)
            record("E2E","Actual storefront to staff fulfilment","Chromium + local API + SQLite","PASSED" if proc.returncode==0 else "FAILED",proc.stdout+proc.stderr)
        except subprocess.TimeoutExpired as e:record("E2E","Actual storefront to staff fulfilment","Chromium","FAILED",str(e))
    else:record("E2E","Actual application browser test","Chromium","NOT RUN" if skip_browser else "BLOCKED","No compiled source")
    for id,name in [("SEC","Production security and identity"),("PAY","Real payment provider/signed events"),("OPS","Production deployment and operations"),("AT","Manual assistive technology acceptance"),("AGENT","Independent agent behavioral evaluation")]:
        record(id,name,"Outside synthetic scope","NOT RUN","Requires separate reviewed environment, policy and execution.")
    (out/"quality-results.json").write_bytes(encoded({"rows":rows,"limitations":"Selected synthetic checks only; no production acceptance."}))
    dashboard(out,rows,p,commerce)
    # Preserve the complete relative output tree in a separately hash-inventoried showcase ZIP.
    # No database, credential, environment, node_modules or arbitrary workspace is collected.
    if (out/"docs/manifest.json").exists():
        try:
            approved={}
            manifest=load(out/"docs/manifest.json")
            for name in list(manifest["files"])+["manifest.json"]:
                approved["docs/"+name]=out/"docs"/name
            for name in ["quality-dashboard.html","quality-results.json","commercial-report.json","mock/standalone.html","mock/build-report.json","mock/verification-report.json","mock/LICENSES.txt","office/export-report.json","office/product-documents.docx","office/product-register.xlsx","office/product-documents.pdf","office/product-overview.pptx","screenshots/storefront.png","screenshots/staff.png","screenshots/mobile.png"]:
                if (out/name).is_file():approved[name]=out/name
            if (out/"mock/build-report.json").is_file():
                build_meta=load(out/"mock/build-report.json")
                for name in ["index.html",*[a["path"] for a in build_meta["assets"]]]:
                    approved["mock/modular/"+name]=out/"mock/modular"/name
            for name in ["README.md","discovery.md","product.json","commercial-input.json","backend.py","backend-adapter.js","test_backend.py","browser_test.py","build_showcase.py","mock-parity.json","prototype-policy.json","implementation-prompt.md","mock/index.html","mock/assets/catalogue.js","mock/assets/adapter.js","mock/assets/app.js","mock/assets/store.css"]:
                approved["source/"+name]=HERE/name
            with zipfile.ZipFile(out/"delivery.zip","x",compression=zipfile.ZIP_DEFLATED) as z:
                inventory={}
                for name,path in sorted(approved.items()):
                    data=path.read_bytes();z.writestr(name,data);inventory[name]=hashlib.sha256(data).hexdigest()
                z.writestr("delivery-manifest.json",encoded({"classification":"synthetic","publication":"NOT AUTHORIZED","files":inventory}))
            with zipfile.ZipFile(out/"delivery.zip") as z:
                for name,digest in inventory.items():assert hashlib.sha256(z.read(name)).hexdigest()==digest
        except Exception as e:record("ZIP","Delivery archive","Hash-bound derived artifacts","FAILED",repr(e));(out/"quality-results.json").write_bytes(encoded({"rows":rows}));dashboard(out,rows,p,commerce)
    print(json.dumps({"rows":[{"id":r["id"],"status":r["status"]} for r in rows],"dashboard":str(out/"quality-dashboard.html")},indent=2))
    return 1 if any(r["status"] in ("FAILED","BLOCKED") for r in rows) else 0
if __name__=="__main__":
    a=argparse.ArgumentParser(description=__doc__);a.add_argument("out",type=Path);a.add_argument("--skip-browser",action="store_true");a.add_argument("--skip-office",action="store_true");args=a.parse_args();sys.exit(main(args.out,args.skip_browser,args.skip_office))
