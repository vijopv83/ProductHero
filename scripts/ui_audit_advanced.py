"""Opt-in local browser assertions, comparison and lab instrumentation."""
import re
from time import perf_counter
from collections import defaultdict

STYLE_PROPERTIES=("fontFamily","fontSize","fontWeight","lineHeight","color","backgroundColor","borderRadius","padding","gap")
ACTIONS={"click","fill","select","expect_text","expect_visible","expect_value","expect_hidden","expect_disabled","expect_focus","expect_count","press","expect_sum"}
def validate_steps(steps):
    if not isinstance(steps,list) or len(steps)>50: raise ValueError("Invalid step list")
    for s in steps:
        action=s.get("action")
        if action not in ACTIONS or not isinstance(s.get("selector"),str) or not s["selector"].strip(): raise ValueError("Unsupported step")
        if action in ("fill","select","expect_text","expect_value","press") and not isinstance(s.get("value"),str): raise ValueError("String step value required")
        if action=="expect_count" and (type(s.get("value")) is not int or not 0<=s["value"]<=10000): raise ValueError("Invalid count")
        if action=="expect_sum" and (not isinstance(s.get("total"),str) or not s["total"].strip() or not isinstance(s.get("attribute"),str) or not re.fullmatch(r"data-[a-z][a-z0-9-]*",s["attribute"])): raise ValueError("Reconciliation requires explicit total selector and data attribute")
def validate_advanced(case):
    groups=case.get("style_groups",[])
    if not isinstance(groups,list) or len(groups)>30: raise ValueError("Invalid style groups")
    names=set()
    for g in groups:
        if not isinstance(g.get("id"),str) or not g["id"].strip() or g["id"] in names or not isinstance(g.get("selector"),str) or not g["selector"].strip(): raise ValueError("Invalid style group")
        names.add(g["id"])
        if not isinstance(g.get("context"),str) or not g["context"].strip(): raise ValueError("Explicit comparable style context required")
        props=g.get("properties",list(STYLE_PROPERTIES))
        if not isinstance(props,list) or not props or len(set(props))!=len(props) or any(p not in STYLE_PROPERTIES for p in props): raise ValueError("Unsupported style property")
    if type(case.get("ax_tree",False)) is not bool: raise ValueError("ax_tree must be boolean")
    repeat=case.get("repeat")
    if repeat is not None:
        if type(repeat.get("cycles")) is not int or not 2<=repeat["cycles"]<=20: raise ValueError("Repeat cycles must be 2–20")
        validate_steps(repeat.get("steps"))
        if not repeat["steps"] or repeat["cycles"]*len(repeat["steps"])>200: raise ValueError("Repeat action budget exceeded")
        for k in ("max_cycle_ms","max_heap_growth_bytes"):
            if k in repeat and (type(repeat[k]) not in (int,float) or not 0<=repeat[k]<=1e12): raise ValueError("Invalid lab budget")
def integer(s):
    if not isinstance(s,str) or not re.fullmatch(r"-?\d{1,30}",s): raise ValueError("Expected integer minor-unit string")
    return int(s)
def run_steps(page,steps):
    from playwright.sync_api import expect
    for s in steps:
        l=page.locator(s["selector"]);a=s["action"]
        if a=="click": l.click()
        elif a=="fill": l.fill(s["value"])
        elif a=="select": l.select_option(s["value"])
        elif a=="press": l.press(s["value"])
        elif a=="expect_text": expect(l).to_have_text(s["value"],timeout=5000)
        elif a=="expect_value": expect(l).to_have_value(s["value"],timeout=5000)
        elif a=="expect_visible": expect(l).to_be_visible(timeout=5000)
        elif a=="expect_hidden": expect(l).to_be_hidden(timeout=5000)
        elif a=="expect_disabled": expect(l).to_be_disabled(timeout=5000)
        elif a=="expect_focus": expect(l).to_be_focused(timeout=5000)
        elif a=="expect_count": expect(l).to_have_count(s["value"],timeout=5000)
        elif a=="expect_sum":
            values=l.evaluate_all("(els,key)=>els.map(e=>e.getAttribute(key))",s["attribute"])
            if not values: raise AssertionError("No reconciliation rows")
            total=page.locator(s["total"])
            expect(total).to_have_count(1,timeout=5000)
            actual=integer(total.get_attribute(s["attribute"]))
            expected=sum(integer(v) for v in values)
            if actual!=expected: raise AssertionError(f"Reconciliation mismatch: total {actual}; sum {expected}")
def inspect_advanced(page,case):
    styles=[];issues=[];metrics={}
    for g in case.get("style_groups",[]):
        props=g.get("properties",list(STYLE_PROPERTIES))
        values=page.locator(g["selector"]).evaluate_all("(els,props)=>els.filter(e=>e.getClientRects().length&&getComputedStyle(e).visibility==='visible').map(e=>Object.fromEntries(props.map(p=>[p,getComputedStyle(e)[p]])))",props)
        styles.append({"id":g["id"],"context":g["context"],"properties":props,"values":values[:200],"truncated":len(values)>200})
    if case.get("ax_tree"):
        session=page.context.new_cdp_session(page)
        try:
            nodes=session.send("Accessibility.getFullAXTree")["nodes"]
            roles={"button","link","textbox","combobox","checkbox","radio","switch","slider","spinbutton","menuitem","tab"}
            exposed=[n for n in nodes if not n.get("ignored") and n.get("role",{}).get("value") in roles]
            missing=[n for n in exposed if not str(n.get("name",{}).get("value","")).strip()]
            metrics["ax_tree"]={"exposed_controls":len(exposed),"unnamed_controls":len(missing)}
            for n in missing[:100]: issues.append({"code":"AX_NAME_CANDIDATE","check":"QA-02-03","actual":"Exposed "+n["role"]["value"]+" has empty accessible name","element":"AX node "+str(n.get("nodeId",""))})
        finally: session.detach()
    repeat=case.get("repeat")
    if repeat:
        session=page.context.new_cdp_session(page)
        try:
            before=session.send("Runtime.getHeapUsage")["usedSize"];times=[]
            for _ in range(repeat["cycles"]):
                start=perf_counter();run_steps(page,repeat["steps"]);times.append(round((perf_counter()-start)*1000,2))
            after=session.send("Runtime.getHeapUsage")["usedSize"]
            metrics["repeat"]={"cycles":repeat["cycles"],"cycle_ms":times,"heap_before":before,"heap_after":after,"heap_delta":after-before,"limitations":"Observed lab samples; includes automation overhead, no forced GC or leak-free/INP claim."}
            if "max_cycle_ms" in repeat and max(times)>repeat["max_cycle_ms"]: issues.append({"code":"CYCLE_BUDGET","check":"QA-03-02","actual":"Observed cycle exceeded declared lab budget","element":"repeat"})
            if "max_heap_growth_bytes" in repeat and after-before>repeat["max_heap_growth_bytes"]: issues.append({"code":"HEAP_BUDGET","check":"QA-03-05","actual":"Observed heap delta exceeded declared budget; investigate, not proof of leak","element":"repeat"})
        finally: session.detach()
    return {"styles":styles,"issues":issues,"metrics":metrics}
def compare_styles(observations):
    groups=defaultdict(list)
    for c in observations:
        for g in c.get("advanced",{}).get("styles",[]):
            groups[(g["id"],g["context"],tuple(g["properties"]))].append((c["id"],g))
    out=[]
    for (name,context,props),records in groups.items():
        values=[(case,v) for case,g in records for v in g["values"]]
        missing=any(not g["values"] or g["truncated"] for _,g in records)
        status="REVIEW REQUIRED" if missing or len({c for c,_ in values})<2 else "CONSISTENT" if all(v==values[0][1] for _,v in values) else "DIFFERENT"
        out.append({"id":name,"context":context,"properties":list(props),"status":status,"observations":[{"case":c,"style":v} for c,v in values],"limitations":"Only explicitly grouped visible equivalents; review intended variants."})
    return out
