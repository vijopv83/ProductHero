#!/usr/bin/env python3
"""Strict new static prototype delivery gate; selected Chromium evidence, not exhaustive analysis."""
import argparse, json, hashlib, sys
from pathlib import Path
from standalone_delivery import build
from verify_standalone import verify

THEMES=("light","dark","mono")
def require(ok,msg):
    if not ok:raise ValueError(msg)
def load(p):return json.loads(Path(p).read_text(encoding="utf-8"))
def validate(plan):
    policy=plan.get("policy",{})
    require(policy.get("schema")==1,"Explicit prototype policy required")
    identity=policy.get("identity",{})
    require(all(isinstance(identity.get(k),str) and identity[k].strip() for k in ("product","audience","direction","rationale","design_reference","approval_status")),"Explicit product-specific design identity required")
    require(identity["approval_status"] in ("proposed","approved"),"Design status must be explicit")
    if identity["approval_status"]=="approved":require(bool(identity.get("approval_ref")),"Approval reference required")
    require(set(identity.get("computed",{}))==set(THEMES) and all(isinstance(row,dict) and all(isinstance(row.get(k),str) and row[k] for k in ("canvas","ink","font")) for row in identity["computed"].values()),"Expected rendered identity for all three themes required")
    require(isinstance(identity.get("tokens"),dict) and all(isinstance(identity["tokens"].get(k),str) and identity["tokens"][k].strip() for k in ("canvas","ink","accent","font")),"Declare identity token values")
    require(isinstance(policy.get("theme_control"),str) and policy["theme_control"],"Real theme control required")
    hooks=policy.get("nonstyling_hooks",{})
    require(isinstance(hooks,dict) and all(isinstance(k,str) and k and isinstance(v,str) and v.strip() for k,v in hooks.items()),"Nonstyling hooks require reasons")
    declared=policy.get("daisy_classes")
    require(isinstance(declared,list) and declared and len(set(declared))==len(declared) and all(isinstance(x,str) and x and not any(c.isspace() for c in x) for x in declared),"Declare actual daisyUI component classes")
    require(not set(declared)&set(hooks),"DaisyUI classes cannot be exempted as hooks")
    dynamic=policy.get("dynamic_classes",[])
    require(isinstance(dynamic,list) and all(isinstance(x,str) and x and not any(c.isspace() for c in x) for x in dynamic),"Declare finite dynamically generated classes")
    groups=policy.get("consistency_groups")
    require(isinstance(groups,list) and groups and len({g.get("id") for g in groups})==len(groups),"Define unique component consistency groups")
    permitted={"fontFamily","fontSize","fontWeight","lineHeight","borderRadius","borderTopWidth","paddingTop","paddingRight","paddingBottom","paddingLeft","color","backgroundColor"}
    for g in groups:
        require(g.get("id") and isinstance(g.get("selectors"),dict) and len(g["selectors"])>=2 and all(isinstance(s,str) and s for s in g["selectors"].values()),"Compare component variants across at least two named cases")
        require(g.get("properties") and set(g["properties"])<=permitted,"Unsupported consistency property")
    cases=plan.get("cases",[])
    require(cases and len({c["id"] for c in cases})==len(cases),"Unique explicit cases required")
    ids={c["id"] for c in cases}
    for g in groups:require(set(g["selectors"])<=ids,"Unknown consistency case")
    require(any(c.get("theme_switch") is True for c in cases),"Explicit state-preserving theme-switch case required")
    for c in cases:
        require(c.get("observe") and c.get("steps"),"Explicit assertions and observations required")
        require(any(s["action"].startswith("expect_") for s in c["steps"]),"Expected assertions required")
        if c.get("theme_switch"):
            require({s.get("value") for s in c["steps"] if s["action"]=="select" and s.get("selector")==policy["theme_control"]}>=set(THEMES),"Theme switch must exercise all three appearances")
            require(sum(s["action"].startswith("expect_") for s in c["steps"])>=3,"Theme switch requires state assertions")
    return policy

def expand(plan):
    policy=validate(plan);cases=[]
    for c in plan["cases"]:
        for theme in THEMES:
            cases.append({**c,"id":c["id"]+"--"+theme,"policy_case":c["id"],"policy_theme":theme,
                          "steps":[{"action":"select","selector":policy["theme_control"],"value":theme}]+c["steps"]})
    return {"cases":cases,"policy":policy}

# CSSOM covers parsed local stylesheets, including nested rules and escaped class selectors.
# It does not prove selector match/specificity or enumerate arbitrary unexecuted JS.
INVENTORY_JS=r"""({compiledPath})=>{
  const decode=s=>s.replace(/\\(?:([0-9a-fA-F]{1,6})(?:\r\n|[ \n\r\t\f])?|([^\n\r\f]))/g,(_,h,c)=>h?String.fromCodePoint(Math.min(parseInt(h,16),0x10ffff)):c);
  const all=new Set(),compiled=new Set(),actual=new Set(),blocked=[];
  function scan(rules,target){for(const r of rules){
    if(r.selectorText){
      const sel=r.selectorText.replace(/"(?:\\.|[^"\\])*"|'(?:\\.|[^'\\])*'/g,"");
      for(const m of sel.matchAll(/\.((?:\\(?:[0-9a-fA-F]{1,6}(?:\r\n|[ \n\r\t\f])?|[^\n\r\f])|[-_a-zA-Z0-9\u0080-\uffff])+)/g))target.add(decode(m[1]));
    }
    if(r.cssRules)scan(r.cssRules,target);
  }}
  for(const s of document.styleSheets){try{const found=new Set();scan(s.cssRules,found);for(const c of found)all.add(c);if(s.href&&new URL(s.href).pathname.endsWith("/"+compiledPath))for(const c of found)compiled.add(c)}catch(e){blocked.push(String(e))}}
  for(const e of document.querySelectorAll("[class]"))for(const c of e.classList)actual.add(c);
  return {all:[...all].sort(),compiled:[...compiled].sort(),actual:[...actual].sort(),blocked};
}"""
def inspect_classes(page,policy,lane,compiled_path):
    inventory=page.evaluate(INVENTORY_JS,{"compiledPath":compiled_path})
    available=set(inventory["all"])
    actual=set(inventory["actual"])
    absent=sorted((actual|set(policy.get("dynamic_classes",[])))-available-set(policy.get("nonstyling_hooks",{})))
    missing_daisy=sorted(set(policy["daisy_classes"])-set(inventory["compiled"])) if lane=="modular-http" else []
    return {"observed":sorted(actual),"selector_count":len(available),"missing":absent,"missing_compiled_daisy":missing_daisy,"unreadable_stylesheets":inventory["blocked"]}

def semantic(observations):
    return {k:[{a:b for a,b in x.items() if a in ("text","value","disabled","hidden","naturalWidth","naturalHeight")} for x in v] for k,v in observations.items()}

def finish(page,policy,case):
    identity=policy["identity"]; actual={}
    for k,prop in (("canvas","backgroundColor"),("ink","color"),("font","fontFamily")):
        actual[k]=page.locator("body").evaluate("(e,p)=>getComputedStyle(e)[p]",prop)
    # Explicit expected computed values per theme, supplied by the product owner/design contract.
    expected=identity.get("computed",{}).get(page.locator("html").get_attribute("data-theme"),{})
    require(set(expected)>= {"canvas","ink","font"},"Missing expected rendered identity values for active theme")
    require(all(actual[k]==expected[k] for k in actual),"Rendered identity mismatch: "+str(actual))
    samples=[]
    for g in policy["consistency_groups"]:
        selector=g["selectors"].get(case["policy_case"])
        if not selector:continue
        values=page.locator(selector).evaluate_all("(els,props)=>els.filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility==='visible').map(e=>Object.fromEntries(props.map(p=>[p,getComputedStyle(e)[p]])))",g["properties"])
        require(bool(values),"No visible consistency sample: "+g["id"])
        require(all(v==values[0] for v in values),"Inconsistent component instances: "+g["id"])
        samples.append({"id":g["id"],"values":values[0],"count":len(values)})
    return {"identity":actual,"components":samples}

def aggregate(result,policy):
    groups={};semantics={};downloads={};problems=[]
    for row in result["cases"]:
        base,theme=row["id"].rsplit("--",1)
        for lane in row["lanes"]:
            if lane.get("status")!="PASSED":continue
            key=(base,lane["lane"]);sem=semantic(lane["observations"])
            if key in semantics and semantics[key]!=sem:problems.append("Theme functional state differs: "+str(key))
            semantics[key]=sem
            if key in downloads and downloads[key]!=lane.get("downloads",[]):problems.append("Theme download differs: "+str(key))
            downloads[key]=lane.get("downloads",[])
            for sample in lane.get("policy_observation",{}).get("components",[]):
                k=(sample["id"],theme,lane["lane"])
                if k in groups and groups[k]!=sample["values"]:problems.append("Cross-case component mismatch: "+str(k))
                groups[k]=sample["values"]
    for group in policy["consistency_groups"]:
        for theme in THEMES:
            for lane in ("modular-http","standalone-file-offline"):
                if (group["id"],theme,lane) not in groups:problems.append("Missing component comparison evidence: "+group["id"]+"/"+theme+"/"+lane)
    return {"status":"FAILED" if problems else "PASSED","problems":problems,"component_group_observations":len(groups),"limitations":"Declared variants and tested states only; human design identity and rendered accessibility review separate."}

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("site",type=Path);p.add_argument("out",type=Path);p.add_argument("plan",type=Path);p.add_argument("--version",required=True);p.add_argument("--licenses",type=Path)
    a=p.parse_args()
    try:
        plan=expand(load(a.plan))
        build(a.site,a.out,a.version,load(a.licenses) if a.licenses else {})
        result=verify(a.out,plan,a.out/"verification-report.json")
        print(json.dumps({"status":result["status"],"policy":result.get("policy"),"cases":len(result["cases"])},indent=2))
        return 0 if result["status"]=="PASSED" else 1
    except Exception as exc:print("BLOCKED:",repr(exc),file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
