#!/usr/bin/env python3
"""Run ProductHero package checks, not product UAT or behavioral release approval."""
import argparse
from collections import Counter
from contextlib import contextmanager
from datetime import datetime, timezone
from functools import partial
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
from threading import Thread

ROOT=Path(__file__).resolve().parents[1]

class Runner:
    def __init__(self,compact=False):
        self.results=[]
        self.compact=compact
    def record(self,name,status,detail="",command=None,returncode=None):
        self.results.append({"check":name,"status":status,"detail":detail,"command":command,"returncode":returncode})
        print(f"{status}: {name}",flush=True)
        if detail:
            if self.compact and status=="PASSED":
                print("Successful output retained in JSON report; inspect warnings or limitations there.",flush=True)
            else:
                print(detail,flush=True)
        return status=="PASSED"
    def run(self,name,command,cwd=ROOT,env=None,timeout=240,failure_status="FAILED"):
        command=[str(x) for x in command]
        try:
            result=subprocess.run(command,cwd=cwd,env=env,capture_output=True,text=True,errors="replace",timeout=timeout)
            output=result.stdout+result.stderr
            return self.record(name,"PASSED" if result.returncode==0 else failure_status,output[-120000:],command,result.returncode)
        except FileNotFoundError as exc:
            return self.record(name,"BLOCKED",str(exc),command)
        except subprocess.TimeoutExpired:
            return self.record(name,"BLOCKED",f"Timed out after {timeout}s; investigate environment or test hang",command)
        except OSError as exc:
            return self.record(name,"BLOCKED",str(exc),command)

@contextmanager
def serve(site):
    server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(site)))
    thread=Thread(target=server.serve_forever,daemon=True)
    thread.start()
    try:
        yield f"http://127.0.0.1:{server.server_port}"
    finally:
        server.shutdown()
        server.server_close()
        thread.join()

def core(r,base_ref):
    py=sys.executable
    checks=[
      ("package structure",[py,"scripts/validate_skill_package.py"]),
      ("Python package tests",[py,"-m","unittest","discover","-s","tests","-v"]),
      ("commercial tests",[py,"-m","unittest","discover","-s","commercial/tests","-v"]),
      ("palette reproducibility",["node","ui-kit/palettes/build.cjs","--check"]),
      ("palette compiler",["node","ui-kit/palettes/test.cjs"]),
      ("runtime core",["node","prototype-runtime/tests/core.test.cjs"]),
      ("enterprise component core",["node","ui-kit/tests/enterprise.test.cjs"]),
      ("UI audit scoring and preservation",["node","scripts/ui-audit.test.cjs"]),
      ("UI audit native CLI and report",["node","scripts/ui-audit-cli.test.cjs"]),
      ("project index core",["node","scripts/project-intelligence.test.cjs"]),
      ("project index CLI",["node","scripts/project-intelligence-cli.test.cjs"]),
      ("UI kit structure",["node","ui-kit/scripts/check.mjs"]),
    ]
    for name,cmd in checks: r.run(name,cmd)
    if base_ref:
        r.run("prior capability comparison",[py,"scripts/check_capabilities.py","--base-ref",base_ref])
    else:
        r.record("prior capability comparison","NOT RUN","Supply an independently chosen --base-ref; structural checks alone are not preservation evidence.")

def browser(r,allow_fallback,build_ui):
    from scaffold import compiled_asset
    if build_ui:
        if not (ROOT/"ui-kit/node_modules").is_dir():
            r.record("local daisyUI build","BLOCKED","Install approved UI dependencies first; the runner does not install packages.")
        else:
            r.run("local daisyUI build",["npm","run","build"],ROOT/"ui-kit")
    else:
        r.record("local daisyUI build","NOT RUN","No build requested; inspect existing verified assets below.")
    try:
        css=compiled_asset(ROOT)
        if css is None:
            r.record("compiled CSS provenance","BLOCKED","Build marker pending; no verified compiled daisyUI.")
        else: r.record("compiled CSS provenance","PASSED","Output and recorded build inputs match.")
    except (OSError,ValueError,TypeError) as exc:
        r.record("compiled CSS provenance","FAILED",str(exc))
        r.record("browser suites","NOT RUN","Stale or invalid build; do not fall back silently.")
        return
    if css is None and not allow_fallback:
        r.record("browser suites","NOT RUN","Compile CSS or explicitly request --allow-fallback.")
        return
    if not r.run("browser prerequisite",[sys.executable,"-c","from playwright.sync_api import sync_playwright; p=sync_playwright().start(); b=p.chromium.launch(); b.close(); p.stop()"],timeout=60,failure_status="BLOCKED"):
        r.record("browser suites","NOT RUN","Install Playwright and Chromium or resolve launch failure.")
        return
    mode="daisyui" if css is not None else "native"
    env={**os.environ,"PH_EXPECT_LIBRARY":mode}
    try:
        with tempfile.TemporaryDirectory(prefix="producthero-verify-") as tmp:
            dest=Path(tmp)/"product"
            if not r.run("scaffold smoke",[sys.executable,"scripts/scaffold.py",dest]+(["--allow-fallback"] if allow_fallback else [])):
                r.record("scaffold browser suite","NOT RUN","Scaffold creation failed.")
            else:
                with serve(dest/"site") as url:
                    r.run("scaffold browser suite",[sys.executable,"prototype-runtime/tests/test_browser.py"],env={**env,"PH_TEST_URL":url})
            with serve(ROOT/"ui-kit/site") as url:
                r.run("workbench browser suite",[sys.executable,"ui-kit/tests/test_workbench.py"],env={**env,"PH_WORKBENCH_URL":url+"/index.html"})
                r.run("palette browser suite",[sys.executable,"ui-kit/tests/test_palettes.py"],env={**env,"PH_PALETTE_URL":url+"/palettes.html"})
                r.run("enterprise browser suite",[sys.executable,"ui-kit/tests/test_enterprise.py"],env={**env,"PH_ENTERPRISE_URL":url+"/enterprise.html"})
                r.run("UI audit seeded browser fixture",[sys.executable,"ui-kit/tests/test_ui_audit_browser.py"])
                r.run("UI audit advanced browser and visual regression",[sys.executable,"ui-kit/tests/test_ui_audit_advanced.py"])
    except OSError as exc:
        r.record("browser environment","BLOCKED",str(exc))
    r.record("legacy starter suite","NOT RUN","Retained separately; use scripts/run_checks.py starter with approved baseline and starter prerequisites.")

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--mode",choices=["core","browser","all"],default="all")
    parser.add_argument("--base-ref",help="Independently selected prior comparison SHA, not approval")
    parser.add_argument("--build-ui",action="store_true",help="Run existing npm build; does not install dependencies")
    parser.add_argument("--allow-fallback",action="store_true",help="Also test labelled original fallback when compiled build is pending; compiled gate remains blocked")
    parser.add_argument("--report",type=Path,help="Optional new JSON file; must not already exist")
    parser.add_argument("--compact",action="store_true",help="Suppress successful check console logs; retain report details")
    a=parser.parse_args()
    if a.compact and not a.report:
        parser.error("--compact requires --report to retain successful output")
    if a.report and (a.report.exists() or a.report.is_symlink() or not a.report.parent.is_dir()):
        parser.error("Report must be a new file with existing parent")
    if a.mode=="core" and (a.build_ui or a.allow_fallback):
        parser.error("UI flags require browser or all mode")
    r=Runner(compact=a.compact)
    if a.mode in ("core","all"): core(r,a.base_ref)
    if a.mode in ("browser","all"): browser(r,a.allow_fallback,a.build_ui)
    counts=dict(Counter(x["status"] for x in r.results))
    try:
        revision=subprocess.check_output(["git","rev-parse","HEAD"],cwd=ROOT,text=True,stderr=subprocess.DEVNULL).strip()
        dirty=subprocess.check_output(["git","status","--porcelain"],cwd=ROOT,text=True,stderr=subprocess.DEVNULL)
    except (OSError,subprocess.CalledProcessError): revision=None;dirty=None
    report={"schema":1,"recorded_at":datetime.now(timezone.utc).isoformat(),"revision":revision,"dirty_worktree":None if dirty is None else bool(dirty.strip()),"version":(ROOT/"VERSION").read_text().strip(),"mode":a.mode,"counts":counts,"checks":r.results,"release":"NOT ASSESSED","behavioral_capability_evaluations":"NOT RUN by this runner","limitations":"Package checks only; no product UAT, complete accessibility, security, capability behavior or release claim. Generated build assets can change worktree."}
    print(json.dumps({k:v for k,v in report.items() if k!="checks"},indent=2))
    if a.report:
        with a.report.open("x",encoding="utf-8") as out: json.dump(report,out,indent=2);out.write("\n")
    # NOT RUN is intentionally disclosed; core and browser are explicitly selected scopes.
    # Missing compiled CSS is BLOCKED even if fallback tests pass.
    return 1 if counts.get("FAILED") or counts.get("BLOCKED") else 0

if __name__=="__main__":
    sys.exit(main())
