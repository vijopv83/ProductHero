#!/usr/bin/env python3
"""Execute an explicit product parity plan against HTTP source and offline file."""
import argparse
import hashlib
import json
from pathlib import Path
import sys
from urllib.parse import urlsplit
from ui_audit_advanced import run_steps
from verify_package import serve

def settle_visual_state(page):
    # Compare finished CSS transitions rather than timing-dependent intermediate colors.
    # Do not disable motion or weaken the exact parity comparison.
    return page.evaluate("""async () => {
      const frame=()=>new Promise(requestAnimationFrame);
      await frame(); await frame();
      const pending=document.getAnimations().filter(a=>a.playState==='running' &&
        Number.isFinite(a.effect?.getComputedTiming().endTime));
      let timer;
      try {
        await Promise.race([Promise.all(pending.map(a=>a.finished.catch(()=>{}))),
          new Promise((_,reject)=>timer=setTimeout(()=>reject(new Error('Finite animations did not settle')),5000))]);
      } finally {clearTimeout(timer);}
      await frame(); await frame();
      return pending.length;
    }""")

def snapshot(page, selectors):
    result={}
    for selector in selectors:
        result[selector]=page.locator(selector).evaluate_all("""els=>els.map(e=>({
          text:e.innerText??e.textContent, value:e.value??null, disabled:e.disabled??null,
          hidden:!!e.hidden, theme:e.getAttribute('data-theme'), palette:e.getAttribute('data-palette'),
          width:getComputedStyle(e).width, color:getComputedStyle(e).color,
          background:getComputedStyle(e).backgroundColor, padding:getComputedStyle(e).padding,
          naturalWidth:e.naturalWidth??null, naturalHeight:e.naturalHeight??null
        }))""")
    return result

def verify(out,plan,report_path):
    from playwright.sync_api import sync_playwright, expect
    out=Path(out).resolve()
    report_path=Path(report_path)
    if report_path.exists(): raise ValueError("Report already exists")
    build=json.loads((out/"build-report.json").read_text())
    standalone=out/"standalone.html"
    if hashlib.sha256(standalone.read_bytes()).hexdigest()!=build["standalone_sha256"]:
        raise ValueError("Standalone hash mismatch")
    for asset in build["assets"]:
        if hashlib.sha256((out/"modular"/asset["path"]).read_bytes()).hexdigest()!=asset["sha256"]:
            raise ValueError("Modular asset hash mismatch: "+asset["path"])
    if hashlib.sha256((out/"modular/index.html").read_bytes()).hexdigest()!=build["source_index_sha256"]:
        raise ValueError("Modular entry hash mismatch")
    cases=plan.get("cases",[])
    if not cases or len({c["id"] for c in cases})!=len(cases):
        raise ValueError("Require unique explicit cases")
    for c in cases:
        steps=c.get("steps",[])
        if not c.get("observe") or not any(s["action"].startswith("expect_") for s in steps) or not any(s["action"] in ("click","fill","select","press","download") for s in steps):
            raise ValueError("Each case needs interaction, expected assertion and observation")
    policy=plan.get("policy")
    if policy:
        from prototype_policy import inspect_classes,finish,aggregate
    result={"status":"BLOCKED","build_sha256":build["standalone_sha256"],"cases":[],"limitations":"Chromium; selected interactions and observations only, not universal functional or security proof."}
    try:
        with sync_playwright() as p, serve(out/"modular") as url:
            browser=p.chromium.launch()
            try:
                for case in cases:
                    row={"id":case["id"],"lanes":[],"status":"FAILED"}
                    result["cases"].append(row)
                    for lane,target in (("modular-http",url+"/index.html"),("standalone-file-offline",standalone.as_uri())):
                        errors=[];unexpected=[];downloads=[]
                        info={"lane":lane,"errors":errors,"unexpected_requests":unexpected,"downloads":downloads}
                        row["lanes"].append(info)
                        ctx=browser.new_context(viewport=case.get("viewport",{"width":1280,"height":900}),accept_downloads=True,service_workers="block")
                        try:
                            def route(r):
                                u=r.request.url
                                if lane=="modular-http" and u.startswith(url+"/") and r.request.method in ("GET","HEAD"):
                                    r.continue_()
                                elif lane=="standalone-file-offline" and u==target and r.request.is_navigation_request():
                                    r.continue_()
                                elif urlsplit(u).scheme in ("data","blob"):
                                    r.continue_()
                                else:
                                    unexpected.append(u);r.abort()
                            ctx.route("**/*",route)
                            if lane=="standalone-file-offline": ctx.set_offline(True)
                            page=ctx.new_page()
                            page.on("pageerror",lambda e:errors.append(str(e)))
                            page.on("request",lambda req: unexpected.append(req.url) if lane=="standalone-file-offline" and req.url!=target and urlsplit(req.url).scheme not in ("data","blob") else None)
                            page.add_init_script("window.phCspViolations=[];document.addEventListener('securitypolicyviolation',e=>window.phCspViolations.push(e.violatedDirective+': '+e.blockedURI));")
                            page.goto(target,wait_until="load")
                            expect(page.locator("html")).to_have_attribute("data-library","daisyui")
                            if policy:
                                info["class_checks"]=[]
                            def check_classes():
                                if policy:
                                    evidence=inspect_classes(page,policy,lane,build.get("compiled_path","assets/daisyui.css"))
                                    info["class_checks"].append(evidence)
                                    if evidence["missing"] or evidence["missing_compiled_daisy"] or evidence["unreadable_stylesheets"]:
                                        raise AssertionError("Missing or unreadable CSS selectors: "+str(evidence))
                            check_classes()
                            for step in case["steps"]:
                                if step["action"]=="download":
                                    with page.expect_download() as pending:
                                        page.locator(step["selector"]).click()
                                    d=pending.value
                                    if d.failure(): raise AssertionError(d.failure())
                                    data=d.path().read_bytes()
                                    if step.get("contains") and step["contains"].encode() not in data:
                                        raise AssertionError("Download missing expected content")
                                    downloads.append({"filename":d.suggested_filename,"sha256":hashlib.sha256(data).hexdigest()})
                                elif step["action"]=="expect_style":
                                    actual=page.locator(step["selector"]).evaluate("(e,p)=>getComputedStyle(e).getPropertyValue(p)",step["property"])
                                    if actual!=step["value"]: raise AssertionError("Style mismatch: "+str(actual))
                                elif step["action"]=="expect_image":
                                    expect(page.locator(step["selector"])).to_be_visible()
                                    if not page.locator(step["selector"]).evaluate("e=>e.complete&&e.naturalWidth>0"):
                                        raise AssertionError("Image failed to decode")
                                else:
                                    run_steps(page,[step])
                                if policy and step["action"]=="select" and step.get("selector")==policy["theme_control"]:
                                    expect(page.locator("html")).to_have_attribute("data-theme",step["value"])
                                check_classes()
                            if policy and not case.get("theme_switch"):
                                expect(page.locator("html")).to_have_attribute("data-theme",case["policy_theme"])
                            info["settled_finite_animations"]=settle_visual_state(page)
                            info["observations"]=snapshot(page,case["observe"])
                            if policy: info["policy_observation"]=finish(page,policy,case)
                            info["csp_violations"]=page.evaluate("window.phCspViolations")
                            if page.evaluate("document.documentElement.scrollWidth")>case.get("viewport",{"width":1280})["width"]:
                                raise AssertionError("Horizontal overflow")
                            if errors or unexpected or info["csp_violations"]:
                                raise AssertionError("Browser or offline dependency failure")
                            info["status"]="PASSED"
                        except Exception as exc:
                            info["status"]="FAILED";info["exception"]=str(exc)
                        finally:
                            ctx.close()
                    left,right=row["lanes"]
                    if all(x.get("status")=="PASSED" for x in row["lanes"]) and left["observations"]==right["observations"] and left["downloads"]==right["downloads"]:
                        row["status"]="PASSED"
                    print(case["id"],row["status"],flush=True)
                    if row["status"]!="PASSED": print(json.dumps(row,indent=2),flush=True)
                result["browser"]=browser.version
                result["status"]="PASSED" if all(c["status"]=="PASSED" for c in result["cases"]) else "FAILED"
                if policy:
                    result["policy"]=aggregate(result,policy)
                    if result["policy"]["status"]!="PASSED":result["status"]="FAILED"
            finally: browser.close()
    except Exception as exc:
        result["status"]="BLOCKED";result["exception"]=repr(exc)
    finally:
        with report_path.open("x",encoding="utf-8") as f:json.dump(result,f,indent=2);f.write("\n")
    return result

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("out",type=Path);p.add_argument("plan",type=Path);p.add_argument("report",type=Path)
    a=p.parse_args()
    return 0 if verify(a.out,json.loads(a.plan.read_text()),a.report)["status"]=="PASSED" else 1

if __name__=="__main__":sys.exit(main())
