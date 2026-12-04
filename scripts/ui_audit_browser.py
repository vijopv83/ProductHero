#!/usr/bin/env python3
"""Local synthetic browser evidence, not complete WCAG or business verification."""
import argparse, hashlib, json, re, sys
from pathlib import Path
from urllib.parse import urlsplit
from datetime import datetime, timezone

SCAN=r"""() => {
 const issues=[],add=(code,check,actual,element="document")=>issues.push({code,check,actual,element});
 const visible=e=>{const s=getComputedStyle(e),r=e.getBoundingClientRect();return r.width>0&&r.height>0&&s.visibility==="visible"&&s.display!=="none"&&!e.closest("[hidden]");};
 const id=e=>e.id?"#"+e.id:e.tagName.toLowerCase()+"["+Array.from(document.querySelectorAll(e.tagName)).indexOf(e)+"]";
 if(document.documentElement.scrollWidth>innerWidth+1)add("PAGE_OVERFLOW","QA-01-05",document.documentElement.scrollWidth+"px > "+innerWidth+"px");
 const ids=new Set();for(const e of document.querySelectorAll("[id]")){if(ids.has(e.id))add("DUPLICATE_ID","QA-02-03","Duplicate ID",id(e));ids.add(e.id);}
 for(const a of document.querySelectorAll('a[href^="#"]'))if(visible(a)&&a.getAttribute("href").length>1){let target;try{target=decodeURIComponent(a.hash.slice(1));}catch{target=a.hash.slice(1);}if(!document.getElementById(target)&&!document.getElementsByName(target).length)add("MISSING_ANCHOR","UX-01-01","Missing same-document anchor",id(a));}
 for(const e of document.querySelectorAll("button,input:not([type=hidden]),select,textarea,[role=button],a[href]"))if(visible(e)){
  const labelled=(e.getAttribute("aria-labelledby")||"").split(/\s+/).some(k=>document.getElementById(k)?.textContent.trim());
  const content=e.matches("button,[role=button],a")&&(e.textContent.trim()||e.querySelector("img[alt]:not([alt=''])"));
  const native=e.labels?.length&&[...e.labels].some(l=>l.textContent.trim())||e.matches("input[type=submit],input[type=reset]")||e.matches("input[type=button]")&&e.value||e.matches("input[type=image]")&&e.alt;
  if(!labelled&&!e.getAttribute("aria-label")?.trim()&&!e.title&&!content&&!native)add("NAME_CANDIDATE","QA-02-03","No obvious accessible-name source; confirm with accessibility tree",id(e));
 }
 for(const e of document.images)if(visible(e)&&e.complete&&!e.naturalWidth)add("BROKEN_IMAGE","QA-05-04","Image has zero natural width",id(e));
 const color=s=>{const m=s.match(/^rgba?\(\s*([\d.]+),\s*([\d.]+),\s*([\d.]+)(?:,\s*([\d.]+))?\)$/);return m?[+m[1],+m[2],+m[3],m[4]===undefined?1:+m[4]]:null;};
 const lum=c=>c.slice(0,3).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);
 let examined=0,skipped=0;
 for(const e of document.querySelectorAll("body *")){if(!visible(e)||!Array.from(e.childNodes).some(n=>n.nodeType===3&&n.textContent.trim())||e.matches("script,style,option,svg *,canvas")||e.closest("[disabled],[aria-disabled=true]"))continue;
 const s=getComputedStyle(e),fg=color(s.color);let bg=null,complex=false;for(let p=e;p;p=p.parentElement){const t=getComputedStyle(p),c=color(t.backgroundColor);if(t.opacity!=="1"||t.backgroundImage!=="none"||t.mixBlendMode!=="normal"||t.filter!=="none"){complex=true;break;}if(!bg&&c&&c[3]===1)bg=c;else if(!bg&&c&&c[3]>0){complex=true;break;}}
 if(complex||!fg||fg[3]!==1||!bg){skipped++;continue;}examined++;const ratio=(Math.max(lum(fg),lum(bg))+.05)/(Math.min(lum(fg),lum(bg))+.05),size=parseFloat(s.fontSize),weight=parseInt(s.fontWeight),min=size>=24||size>=18.6667&&weight>=700?3:4.5;
 if(ratio<min)add("CONTRAST_CANDIDATE","UI-03-02","Simple opaque contrast "+ratio.toFixed(3)+":1; target "+min+":1",id(e));
 }
 return {issues:issues.slice(0,500),truncated:issues.length>500,contrast:{examined,skipped},viewport:{width:innerWidth,height:innerHeight},theme:document.documentElement.dataset.theme||"unspecified",navigation_ms:performance.getEntriesByType("navigation")[0]?.duration??null,limitations:"Heuristic DOM candidates; no complete accessible-name, contrast, clipping, overlap, focus or WCAG analysis."};
}"""
def origin(url):
    x=urlsplit(url)
    if x.scheme!="http" or x.hostname not in ("127.0.0.1","localhost","::1") or x.username or x.password:
        raise ValueError("Use an authorized local synthetic HTTP origin only")
    return (x.scheme,x.hostname,x.port or 80)
def capture(plan,out):
    from playwright.sync_api import sync_playwright,expect
    if plan.get("schema")!=1 or not isinstance(plan.get("revision"),str) or not plan["revision"].strip() or not isinstance(plan.get("cases"),list) or not 1<=len(plan["cases"])<=100:
        raise ValueError("Invalid browser plan")
    base=origin(plan["cases"][0]["url"]);ids=set()
    for c in plan["cases"]:
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",c["id"]) or c["id"] in ids or origin(c["url"])!=base or not all(type(c[k]) is int and 240<=c[k]<=3000 for k in ("width","height")) or not isinstance(c.get("context"),str) or not c["context"].strip():
            raise ValueError("Invalid or duplicate case; same local origin required")
        ids.add(c["id"])
        if len(c.get("steps",[]))>50: raise ValueError("Step limit exceeded")
        for s in c.get("steps",[]):
            if s.get("action") not in ("click","fill","select","expect_text","expect_visible","expect_value") or not isinstance(s.get("selector"),str) or not s["selector"].strip(): raise ValueError("Unsupported step")
            if s["action"] in ("fill","select","expect_text","expect_value") and not isinstance(s.get("value"),str): raise ValueError("Step value required")
    out.mkdir(parents=False,exist_ok=False)
    cases=[];observations=[]
    with sync_playwright() as p:
        browser=p.chromium.launch()
        try:
            for c in plan["cases"]:
                errors=[];blocked=[]
                ctx=browser.new_context(viewport={"width":c["width"],"height":c["height"]},device_scale_factor=1,reduced_motion="reduce",service_workers="block")
                def route(r):
                    try: allowed=origin(r.request.url)==base and r.request.method in ("GET","HEAD")
                    except ValueError: allowed=False
                    if allowed: r.continue_()
                    else: blocked.append("Nonlocal or non-read request blocked");r.abort()
                ctx.route("**/*",route)
                page=ctx.new_page()
                page.set_default_timeout(5000)
                page.on("pageerror",lambda e:errors.append({"code":"PAGE_ERROR","actual":str(e)[:500]}))
                page.on("console",lambda m:errors.append({"code":"CONSOLE_ERROR","actual":m.text[:500]}) if m.type=="error" else None)
                page.on("response",lambda r:errors.append({"code":"HTTP_ERROR","actual":str(r.status)+" "+urlsplit(r.url).path}) if r.status>=400 else None)
                page.on("requestfailed",lambda r:errors.append({"code":"REQUEST_FAILED","actual":urlsplit(r.url).path[:200]}) )
                try:
                    page.goto(c["url"],wait_until="load",timeout=15000)
                    for s in c.get("steps",[]):
                        l=page.locator(s["selector"])
                        action=s["action"]
                        if action=="click": l.click()
                        elif action=="fill": l.fill(s["value"])
                        elif action=="select": l.select_option(s["value"])
                        elif action=="expect_text": expect(l).to_have_text(s["value"],timeout=5000)
                        elif action=="expect_value": expect(l).to_have_value(s["value"],timeout=5000)
                        else: expect(l).to_be_visible(timeout=5000)
                    page.evaluate("() => Promise.race([document.fonts.ready,new Promise((_,reject)=>setTimeout(()=>reject(Error('font readiness timeout')),5000))])")
                    result=page.evaluate(SCAN)
                    img=out/(c["id"]+".png")
                    page.screenshot(path=str(img),animations="disabled",caret="hide",timeout=10000)
                    context=json.dumps({"declared":c["context"],"viewport":result["viewport"],"theme":result["theme"],"browser":browser.version,"path":urlsplit(page.url).path,"steps":c.get("steps",[])},sort_keys=True)
                    cases.append({"id":c["id"],"context":context,"sha256":hashlib.sha256(img.read_bytes()).hexdigest(),"image":img.name})
                    observations.append({"id":c["id"],"status":"OBSERVED","result":result,"errors":errors,"blocked":blocked,"evidence":img.name})
                except Exception as exc:
                    observations.append({"id":c["id"],"status":"BLOCKED","reason":str(exc)[:500],"errors":errors,"blocked":blocked})
                finally: ctx.close()
        finally: browser.close()
    report={"schema":1,"revision":plan["revision"],"date":datetime.now(timezone.utc).isoformat(),"cases":observations,"limitations":"Local synthetic snapshots only. Requests outside origin or non-GET/HEAD blocked. Findings require confirmation; no automatic core PASS. Role, workflow, complete accessibility and performance require separate assertions."}
    (out/"observations.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    (out/"visual-manifest.json").write_text(json.dumps({"schema":1,"revision":plan["revision"],"cases":cases},indent=2)+"\n",encoding="utf-8")
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("plan",type=Path);p.add_argument("out",type=Path);a=p.parse_args()
    try:
        report=capture(json.loads(a.plan.read_text()),a.out)
        print(json.dumps(report,indent=2))
        return 1 if any(c["status"]!="OBSERVED" or c.get("errors") or c.get("blocked") or c.get("result",{}).get("issues") for c in report["cases"]) else 0
    except (OSError,ValueError,TypeError,KeyError,ImportError) as e:
        print("BLOCKED / INVALID:",e,file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
