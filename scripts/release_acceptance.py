#!/usr/bin/env python3
"""Release verification experiments; synthetic fixtures are not product UAT."""
import argparse
import json
import math
import statistics
import subprocess
import sys
import time
from datetime import datetime, timezone
from pathlib import Path

from ui_audit_advanced import run_steps
from ui_audit_browser import SCAN
from verify_package import serve

ROOT = Path(__file__).resolve().parents[1]
DOMAINS = {
    "nbfc_audit": ("Audit finding", "Auditor", "Audit reviewer", "Branch response", 350),
    "private_equity": ("Capital call", "Fund preparer", "Fund reviewer", "Correct allocation", 120000),
    "hedge_fund": ("NAV reconciliation", "NAV preparer", "NAV reviewer", "Correct valuation", 99999),
    "vision_ai": ("Incident review", "Incident analyst", "Incident supervisor", "Correct evidence", 20),
}
MUTANTS = ("clean", "unauthorized", "wrong_total", "skip_retest", "unnamed")
DETECTORS = {"role": "unauthorized", "reconciliation": "wrong_total",
             "remediation": "skip_retest", "axe_button_name": "unnamed",
             "heuristic_name": "unnamed"}

def fixture(domain, mutation):
    title, maker, reviewer, response, total = DOMAINS[domain]
    hidden = "" if mutation == "unauthorized" else "hidden"
    displayed = total - 1 if mutation == "wrong_total" else total
    submit = "" if mutation == "unnamed" else "Submit correction"
    state = "Closed" if mutation == "skip_retest" else "Retest pending"
    return f"""<!doctype html><html lang="en"><head><meta charset="utf-8">
<title>{title}</title><meta name="viewport" content="width=device-width, initial-scale=1">
<style>body{{font:18px sans-serif;color:#111;background:#fff}}button{{padding:10px;margin:4px;color:#111;background:#eee}}:focus-visible{{outline:3px solid #0044bb}}</style></head>
<body><main><h1>{title}</h1><p id="actor">{maker}</p>
<button id="switch" onclick="document.querySelector('#actor').textContent='{reviewer}';document.querySelector('#approve').hidden=false">Switch to reviewer</button>
<button id="approve" {hidden} onclick="document.querySelector('#state').textContent='Rejected';document.querySelector('#correction').hidden=false;this.hidden=true">Reject</button>
<p id="state" role="status">Pending review</p><p class="amount" data-minor="1">1</p>
<p class="amount" data-minor="{total-1}">{total-1}</p><p id="total" data-minor="{displayed}">Total {displayed}</p>
<section id="correction" hidden><h2>{response}</h2><label for="reason">Correction evidence</label>
<input id="reason" required><button id="submit" disabled onclick="document.querySelector('#state').textContent='{state}';document.querySelector('#retest').hidden=false">{submit}</button></section>
<button id="retest" hidden onclick="document.querySelector('#state').textContent='Closed'">Independent retest</button>
</main><script>document.querySelector('#reason').oninput=e=>document.querySelector('#submit').disabled=!e.target.value.trim();</script></body></html>"""

def scan_axe(page, axe):
    page.add_script_tag(path=str(axe))
    result = page.evaluate("""async () => {
        const r = await axe.run(document, {runOnly:{type:'tag',values:
          ['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']}});
        return {version:r.testEngine.version, violations:r.violations,
                incomplete:r.incomplete, passes:r.passes.map(x=>x.id)};
    }""")
    if result["version"] != "4.14.1":
        raise RuntimeError("Unexpected axe-core version")
    return result

def check(page, steps):
    try:
        run_steps(page, steps)
        return False
    except AssertionError:
        return True

def s(action, selector, value=None, **kw):
    return dict(action=action, selector=selector, **kw, **({} if value is None else {"value":value}))

def matrix(rows):
    output = {}
    for detector, mutant in DETECTORS.items():
        tp=fp=tn=fn=0
        for row in rows:
            expected=row["mutation"]==mutant
            observed=row["detected"][detector]
            if expected and observed: tp+=1
            elif expected: fn+=1
            elif observed: fp+=1
            else: tn+=1
        output[detector] = dict(TP=tp, FP=fp, TN=tn, FN=fn,
            recall=tp/(tp+fn) if tp+fn else None,
            false_positive_rate=fp/(fp+tn) if fp+tn else None,
            precision=tp/(tp+fp) if tp+fp else None)
    return output

def benchmark(browser, axe, out):
    rows=[]
    ctx=browser.new_context(viewport={"width":1000,"height":800}, service_workers="block")
    ctx.route("**/*", lambda route: route.abort())
    try:
        for domain in DOMAINS:
            for mutation in MUTANTS:
                page=ctx.new_page()
                try:
                    page.set_content(fixture(domain, mutation))
                    detected={}
                    detected["role"]=check(page,[s("expect_hidden","#approve")])
                    detected["reconciliation"]=check(page,[s("expect_sum",".amount",total="#total",attribute="data-minor")])
                    run_steps(page,[s("click","#switch"),s("expect_visible","#approve"),s("click","#approve"),
                        s("expect_text","#state","Rejected"),s("expect_disabled","#submit"),
                        s("fill","#reason","Synthetic corrected evidence"),s("press","#submit","Enter")])
                    detected["remediation"]=check(page,[s("expect_text","#state","Retest pending")])
                    axe_result=scan_axe(page,axe)
                    detected["axe_button_name"]=any(v["id"]=="button-name" and any("#submit" in n["target"] for n in v["nodes"]) for v in axe_result["violations"])
                    issues=page.evaluate(SCAN)["issues"]
                    detected["heuristic_name"]=any(i["code"]=="NAME_CANDIDATE" and i["element"]=="#submit" for i in issues)
                    run_steps(page,[s("click","#retest"),s("expect_text","#state","Closed")])
                    rows.append(dict(domain=domain,mutation=mutation,detected=detected,
                        axe=axe_result,heuristics=issues))
                    print(domain,mutation,detected,flush=True)
                finally: page.close()
    finally: ctx.close()
    scores=matrix(rows)
    # Unrelated axe violations on clean fixtures cannot be hidden by target-only metrics.
    clean_violations=sum(len(row["axe"]["violations"]) for row in rows if row["mutation"]=="clean")
    passed=all(x["FN"]==0 and x["FP"]==0 for x in scores.values()) and clean_violations==0
    return dict(status="PASSED" if passed else "FAILED",cases=rows,metrics=scores,
        clean_axe_violations=clean_violations,
        limitations="20 synthetic cases, 5 detector-level binary decisions each; non-independent mutations, not population estimates. axe incomplete needs human review.")

def lab_axe(browser, axe):
    from playwright.sync_api import expect
    results=[]
    with serve(ROOT/"ui-kit/site") as url:
        ctx=browser.new_context(viewport={"width":1280,"height":900},service_workers="block")
        ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(url+"/") and route.request.method in ("GET","HEAD") else route.abort())
        try:
            for path in ("index.html","enterprise.html","palettes.html"):
                page=ctx.new_page()
                try:
                    page.goto(url+"/"+path,wait_until="load")
                    # A fallback-only scan must not hide compiled-library regressions.
                    if path in ("index.html","enterprise.html"):
                        expect(page.locator("html")).to_have_attribute("data-library","daisyui")
                    states=[("initial",scan_axe(page,axe))]
                    if path in ("index.html","enterprise.html"):
                        for theme in ("dark","mono","light"):
                            page.locator("#theme").select_option(theme)
                            expect(page.locator("html")).to_have_attribute("data-theme",theme)
                            states.append((theme,scan_axe(page,axe)))
                    if path=="enterprise.html":
                        page.locator("#form").get_by_role("button",name="Validate and submit").click()
                        states.append(("invalid_form",scan_axe(page,axe)))
                    for state,result in states:
                        print(path,state,"violations",len(result["violations"]),
                              "incomplete",len(result["incomplete"]),flush=True)
                        for violation in result["violations"]:
                            for node in violation["nodes"]:
                                print("AXE",violation["id"],node["target"],
                                      node.get("failureSummary",""),flush=True)
                        results.append(dict(page=path,state=state,axe=result))
                finally: page.close()
        finally: ctx.close()
    return dict(status="FAILED" if any(x["axe"]["violations"] for x in results) else "PASSED",
        states=results, limitations="Automated WCAG-tagged rules only. Manual assistive technology and incomplete checks remain open.")

def percentile(values,p):
    return sorted(values)[max(0,math.ceil(p*len(values))-1)]

def endurance(browser, duration, out):
    from playwright.sync_api import expect
    samples=[];times=[];errors=[]
    with serve(ROOT/"ui-kit/site") as url:
        ctx=browser.new_context(viewport={"width":1280,"height":900},service_workers="block")
        ctx.route("**/*",lambda route: route.continue_() if route.request.url.startswith(url+"/") and route.request.method in ("GET","HEAD") else route.abort())
        page=ctx.new_page()
        page.on("pageerror",lambda e:errors.append(str(e)))
        try:
            page.goto(url+"/enterprise.html",wait_until="load")
            expect(page.locator("html")).to_have_attribute("data-library","daisyui")
            session=ctx.new_cdp_session(page)
            def cycle():
                start=time.monotonic()
                search=page.get_by_label("Search requests")
                search.fill("not present")
                expect(page.get_by_text("No matching records")).to_be_visible()
                search.fill("")
                for theme in ("dark","mono","light"):
                    page.locator("#theme").select_option(theme)
                form=page.locator("#form")
                form.get_by_label("Reference").fill("REQ-SYNTH")
                form.get_by_label("Decision").select_option("Approve")
                form.get_by_role("button",name="Validate and submit").click()
                expect(page.locator("#form-output")).to_contain_text("REQ-SYNTH")
                page.click("#reset-form")
                expect(form.get_by_label("Reference")).to_have_value("")
                return (time.monotonic()-start)*1000
            for _ in range(5): cycle()
            started=time.monotonic()
            def sample():
                session.send("HeapProfiler.collectGarbage")
                data=session.send("Runtime.getHeapUsage")
                dom=session.send("Memory.getDOMCounters")
                samples.append(dict(elapsed_s=round(time.monotonic()-started,3),
                    heap_used_bytes=data["usedSize"],dom=dom,cycles=len(times)))
                (out/"endurance-progress.json").write_text(json.dumps(dict(samples=samples,cycle_ms=times,errors=errors),indent=2))
            sample()
            while time.monotonic()-started < duration:
                times.append(cycle())
                if time.monotonic()-started-samples[-1]["elapsed_s"]>=30: sample()
                if errors: break
            sample()
            elapsed=time.monotonic()-started
        finally: ctx.close()
    n=max(1,len(times)//4)
    first=percentile(times[:n],.95); last=percentile(times[-n:],.95)
    delta=samples[-1]["heap_used_bytes"]-samples[0]["heap_used_bytes"]
    budgets=dict(max_heap_growth_bytes=8*1024*1024,max_p95_growth_ms=max(100,first*.20))
    passed=elapsed>=duration and not errors and delta<=budgets["max_heap_growth_bytes"] and last-first<=budgets["max_p95_growth_ms"]
    return dict(status="PASSED" if passed else "FAILED",duration_s=elapsed,requested_s=duration,
        cycles=len(times),cycle_p50_ms=statistics.median(times),cycle_p95_ms=percentile(times,.95),
        first_quarter_p95_ms=first,last_quarter_p95_ms=last,heap_growth_bytes=delta,
        budgets=budgets,samples=samples,cycle_ms=times,errors=errors,
        limitations="Chromium lab, GC-adjusted JS heap only, not browser process RSS or proof of leak-free production; provisional budgets.")

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument("mode",choices=("benchmark","endurance"))
    ap.add_argument("--axe",type=Path)
    ap.add_argument("--duration",type=int,default=1800)
    ap.add_argument("--out",type=Path,required=True)
    args=ap.parse_args()
    if args.mode=="benchmark" and (not args.axe or not args.axe.is_file()): ap.error("Local pinned axe.min.js required")
    if args.mode=="endurance" and not 60<=args.duration<=7200: ap.error("Duration must be 60–7200 seconds")
    args.out.mkdir(parents=True,exist_ok=False)
    report=dict(mode=args.mode,date=datetime.now(timezone.utc).isoformat(),
        revision=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True).strip(),
        status="BLOCKED",behavioral_evaluations="NOT RUN",assistive_technology="NOT RUN",independent_acceptance="NOT RUN")
    try:
        from playwright.sync_api import sync_playwright
        with sync_playwright() as p:
            browser=p.chromium.launch()
            try:
                report["browser"]=browser.version
                if args.mode=="benchmark":
                    report["benchmark"]=benchmark(browser,args.axe,args.out)
                    report["lab_axe"]=lab_axe(browser,args.axe)
                    report["status"]="PASSED" if all(report[k]["status"]=="PASSED" for k in ("benchmark","lab_axe")) else "FAILED"
                else:
                    report["endurance"]=endurance(browser,args.duration,args.out)
                    report["status"]=report["endurance"]["status"]
            finally: browser.close()
    except Exception as exc:
        report["status"]="BLOCKED";report["error"]=repr(exc)
        raise
    finally:
        (args.out/"report.json").write_text(json.dumps(report,indent=2)+"\n")
        print("Release experiment:",report["status"],flush=True)
    return 0 if report["status"]=="PASSED" else 1

if __name__=="__main__":
    sys.exit(main())
