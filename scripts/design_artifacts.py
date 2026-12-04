"""Generate private, traceable design artifacts from explicit product design inputs."""
import html
import re
from artifact_engine import index,encoded,csv_bytes,markdown_table,require,nonempty

THEMES=("light","mono","dark")
COLORS=("canvas","panel","ink","muted","accent","on-accent","focus","danger","success","line")
STATES=("default","loading","empty","error","disabled","read-only","permission-denied","success")
FONTS={
    "system-ui":"system-ui, sans-serif",
    "system-serif":"Georgia, serif",
    "system-mono":"ui-monospace, monospace",
    "inter":"Inter, system-ui, sans-serif",
    "ibm-plex-sans":"'IBM Plex Sans', system-ui, sans-serif",
    "manrope":"Manrope, system-ui, sans-serif",
    "playfair-display":"'Playfair Display', Georgia, serif",
    "noto-sans":"'Noto Sans', system-ui, sans-serif",
    "jetbrains-mono":"'JetBrains Mono', ui-monospace, monospace"
}
PAIRS=(("ink","canvas"),("ink","panel"),("muted","panel"),("on-accent","accent"),("danger","panel"),("success","panel"))
def luminance(c):
    require(isinstance(c,str) and re.fullmatch(r"#[0-9a-fA-F]{6}",c),"Require six-digit hex color")
    v=[int(c[i:i+2],16)/255 for i in (1,3,5)]
    v=[x/12.92 if x<=0.04045 else ((x+0.055)/1.055)**2.4 for x in v]
    return sum(x*y for x,y in zip(v,(.2126,.7152,.0722)))
def contrast(a,b):
    x,y=sorted((luminance(a),luminance(b)))
    return (y+.05)/(x+.05)
def validate(doc):
    records=index(doc);d=doc.get("design")
    require(isinstance(d,dict) and d.get("schema")==1,"Explicit design schema required")
    require(d.get("status") in ("proposed","approved"),"Design status required")
    require(d["status"]!="approved" or (doc["status"]=="approved" and nonempty(d.get("approval_ref"))),"Approved design needs approved scope and reference")
    require(nonempty(d.get("direction")) and nonempty(d.get("rationale")),"Design direction and rationale required")
    require(d.get("font") in FONTS,"Unknown font profile")
    require(d.get("density") in ("comfortable","compact"),"Density required")
    require(set(d.get("themes",{}))==set(THEMES),"Three explicit themes required")
    checks=[]
    for theme in THEMES:
        c=d["themes"][theme]
        require(set(c)==set(COLORS),"Invalid semantic color keys")
        for v in c.values():luminance(v)
        if theme=="mono":
            require(all(v[1:3].lower()==v[3:5].lower()==v[5:7].lower() for v in c.values()),"Mono must be grayscale")
        for fg,bg in PAIRS:
            ratio=contrast(c[fg],c[bg])
            checks.append({"theme":theme,"foreground":fg,"background":bg,"ratio":round(ratio,3),"threshold":4.5,"status":"PASSED" if ratio>=4.5 else "FAILED"})
    components=d.get("components")
    require(isinstance(components,list),"Explicit component inventory required")
    ids={}
    for row in components:
        rid=row.get("id")
        require(isinstance(rid,str) and re.fullmatch(r"CMP-\d{3,}",rid) and rid not in ids,"Invalid/duplicate component")
        require(all(nonempty(row.get(k)) for k in ("name","anatomy","keyboard","behavior","responsive")),"Incomplete component contract: "+rid)
        require(isinstance(row.get("states"),list) and all(s in STATES for s in row["states"]) and len(set(row["states"]))==len(row["states"]),"Invalid component states")
        ids[rid]=row
    screens=d.get("screens")
    require(isinstance(screens,list),"Explicit screen contracts required")
    seen=set();state_gaps=[];trace=[]
    for s in screens:
        rid=s.get("id")
        require(isinstance(rid,str) and rid not in seen and rid in records and records[rid][0]=="screens" and records[rid][1]["status"]!="retired","Invalid screen contract")
        seen.add(rid)
        require(all(nonempty(s.get(k)) for k in ("primary_action","layout","mobile","keyboard","persona")),"Incomplete screen contract: "+rid)
        if d["status"]=="approved":require(records[rid][1]["status"]=="approved","Approved design links proposed screen")
        require(isinstance(s.get("components"),list) and bool(s["components"]) and all(x in ids for x in s["components"]),"Unknown screen component")
        require(isinstance(s.get("states"),dict) and all(k in STATES and nonempty(v) for k,v in s["states"].items()),"Invalid screen states")
        for state in STATES:
            if state not in s["states"]:state_gaps.append(rid+":"+state)
        for f in doc["features"]:
            if f["status"]!="retired" and rid in f["screens"]:
                for req in f["requirements"]:
                    for tc in [t["id"] for t in doc["tests"] if t["status"]!="retired" and f["id"] in t["features"]] or [""]:
                        trace.append({"screen":rid,"feature":f["id"],"requirement":req,"test":tc,"execution":"NOT RUN"})
    gaps=sorted({s["id"] for s in doc["screens"] if s["status"]!="retired"}-seen)
    return d,checks,gaps,state_gaps,trace

def generate(doc):
    if "design" not in doc:return {"design-status.json":encoded({"status":"BLOCKED","reason":"Reviewed design inputs not supplied; no visual design invented."})}
    d,checks,gaps,state_gaps,trace=validate(doc)
    tokens={"schema":1,"font_profile":d["font"],"font_stack":FONTS[d["font"]],"font_asset_status":"SYSTEM_ONLY" if d["font"].startswith("system-") else "LOCAL_FONT_NOT_SUPPLIED_FALLBACK_EXPECTED","density":d["density"],"themes":d["themes"]}
    css=":root{--ph-font:"+tokens["font_stack"]+";--ph-space:"+("8px" if d["density"]=="compact" else "12px")+";}\n"
    for name in THEMES:
        css+=':root[data-theme="'+name+'"]{'+''.join('--ph-'+k+':'+d["themes"][name][k]+';' for k in COLORS)+'}\n'
    status="GAPS" if gaps or state_gaps or any(x["status"]=="FAILED" for x in checks) else "STRUCTURALLY_MAPPED"
    md="# Design system\n\nDirection: "+d["direction"]+"\n\nRationale: "+d["rationale"]+"\n\nStatus: "+d["status"]+"\n\nFont profile: "+d["font"]+"\n\nDensity: "+d["density"]+"\n\nGenerated token and contract checks are not rendered WCAG or design acceptance.\n"
    screenmd="# Screen design contracts\n\n"+markdown_table(d["screens"],["id","persona","primary_action","layout","mobile","keyboard","components","states"])
    cmpmd="# Component contracts\n\n"+markdown_table(d["components"],["id","name","anatomy","behavior","keyboard","responsive","states"])
    # Canonicalize nested structures in text, so sorted JSON reloading is deterministic.
    def canon(rows):
        return [{k:encoded(v).decode().strip() if isinstance(v,(dict,list)) else v for k,v in row.items()} for row in rows]
    screenmd="# Screen design contracts\n\n"+markdown_table(canon(d["screens"]),["id","persona","primary_action","layout","mobile","keyboard","components","states"])
    cmpmd="# Component contracts\n\n"+markdown_table(canon(d["components"]),["id","name","anatomy","behavior","keyboard","responsive","states"])
    cards="".join('<article><h2>'+html.escape(s["id"]+" "+s["primary_action"])+'</h2><p>'+html.escape(s["layout"])+'</p><p>'+html.escape(s["mobile"])+'</p><button type="button">Example action</button></article>' for s in d["screens"])
    preview=('<!doctype html><html lang="en" data-theme="light"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Design contract preview</title><style>'+css+'body{font:16px var(--ph-font);background:var(--ph-canvas);color:var(--ph-ink);margin:var(--ph-space)}article{background:var(--ph-panel);border:1px solid var(--ph-line);padding:var(--ph-space);margin:12px 0;border-radius:8px}button{background:var(--ph-accent);color:var(--ph-on-accent);border:0;padding:12px;border-radius:6px}button:focus-visible,select:focus-visible{outline:3px solid var(--ph-focus)}p{overflow-wrap:anywhere}</style><h1>Design contract preview</h1><p>Illustrative preview only; buttons are not product actions.</p><label>Theme <select id="theme"><option>light</option><option>mono</option><option>dark</option></select></label>'+cards+'<script>document.getElementById("theme").addEventListener("change",e=>document.documentElement.dataset.theme=e.target.value)</script></html>')
    return {"design-master.md":md.encode(),"design-screens.md":screenmd.encode(),"design-components.md":cmpmd.encode(),
            "design-tokens.json":encoded(tokens),"design-tokens.css":css.encode(),"design-preview.html":preview.encode(),
            "design-traceability.csv":csv_bytes(trace,["screen","feature","requirement","test","execution"]),
            "design-review.json":encoded({"status":status,"contrast_checks":checks,"screen_gaps":gaps,"state_gaps":state_gaps,"rendered_review":"NOT RUN","limitations":"Static semantic text contrast only; rendered component states, focus, typography, asset licenses and human review remain separate."})}
