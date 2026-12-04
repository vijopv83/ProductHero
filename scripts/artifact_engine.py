#!/usr/bin/env python3
"""Generate versioned private artifacts from an explicit canonical product definition."""
import argparse
import csv
import hashlib
import html
import io
import json
from pathlib import Path
import re
import sys
import zipfile

KINDS={"requirements":"REQ","rules":"BR","workflows":"WF","screens":"UI","features":"F","tests":"TC","decisions":"DEC","risks":"RISK","integrations":"INT","fields":"FLD","roles":"ROLE"}
LINKS={"rules":{"requirements":"requirements"},"workflows":{"requirements":"requirements","rules":"rules","roles":"roles"},
       "screens":{"workflows":"workflows"},"features":{"requirements":"requirements","screens":"screens","rules":"rules","fields":"fields","integrations":"integrations"},
       "tests":{"features":"features"},"decisions":{"affects":"*"},"risks":{"affects":"*"},"integrations":{"requirements":"requirements"},"fields":{"screens":"screens"}}
REQUIRED_LINKS={"rules":["requirements"],"workflows":["requirements","roles"],"screens":["workflows"],"features":["requirements","screens"],"tests":["features"],"integrations":["requirements"],"fields":["screens"]}
MODES={"experiment":["brief","rtm","tests"],"client-demo":["brief","workflows","screens","walkthrough","rtm","tests"],
       "mvp":["brief","prd","workflows","screens","backlog","rules","rtm","tests"],
       "developer":["brief","prd","srs","rules","workflows","screens","roles","fields","integrations","backlog","rtm","tests","implementation"],
       "qa":["brief","rules","workflows","roles","rtm","tests","implementation"],
       "project-management":["brief","prd","workflows","backlog","rtm","tests","risks","decisions","implementation"],
       "complete":["brief","prd","srs","rules","workflows","screens","roles","fields","integrations","backlog","rtm","tests","walkthrough","implementation","risks","decisions"]}
def encoded(value):
    return (json.dumps(value,ensure_ascii=False,sort_keys=True,indent=2)+"\n").encode("utf-8")
def sha(data): return hashlib.sha256(data).hexdigest()
def nonempty(s): return isinstance(s,str) and bool(s.strip())
def require(ok,msg):
    if not ok: raise ValueError(msg)
def load(path): return json.loads(Path(path).read_text(encoding="utf-8"))
def index(doc):
    require(isinstance(doc,dict) and doc.get("schema")==1,"Invalid canonical schema")
    for k in ("name","version","objective","scope"):
        require(nonempty(doc.get(k)),"Missing "+k)
    require(doc.get("classification") in ("synthetic","private"),"Classification required")
    require(doc.get("status") in ("proposed","approved"),"Product status required")
    require(doc["status"]!="approved" or nonempty(doc.get("approval_ref")),"Approval reference required; authenticity remains human-reviewed")
    require(isinstance(doc.get("open_questions"),list) and all(nonempty(v) for v in doc["open_questions"]),"Explicit open_questions list required")
    records={}
    for kind,prefix in KINDS.items():
        rows=doc.get(kind)
        require(isinstance(rows,list),"Missing array: "+kind)
        for row in rows:
            require(isinstance(row,dict),"Invalid "+kind+" row")
            rid=row.get("id","")
            require(isinstance(rid,str) and re.fullmatch(prefix+r"-\d{3,}",rid) and rid not in records,"Invalid/duplicate ID: "+str(rid))
            require(nonempty(row.get("text")) and row.get("status") in ("proposed","approved","retired"),"Missing text/status: "+rid)
            require(row["status"]!="approved" or nonempty(row.get("approval_ref")),"Approval reference missing: "+rid)
            if kind=="tests":
                require(all(nonempty(row.get(k)) for k in ("precondition","steps","expected","test_type")),"Incomplete test: "+rid)
                require(row.get("result","NOT RUN")=="NOT RUN","Canonical test definitions cannot assert executed results: "+rid)
            if kind=="requirements":
                require(row.get("priority") in ("Must","Should","Could","Wont"),"Missing priority: "+rid)
            if kind=="screens":
                require(nonempty(row.get("route")),"Missing screen route: "+rid)
            if kind=="features":
                require(nonempty(row.get("acceptance")),"Missing acceptance: "+rid)
            records[rid]=(kind,row)
    for rid,(kind,row) in records.items():
        for key,target in LINKS.get(kind,{}).items():
            refs=row.get(key,[])
            require(isinstance(refs,list) and all(isinstance(x,str) for x in refs) and len(refs)==len(set(refs)),"Invalid references: "+rid+" "+key)
            if key in REQUIRED_LINKS.get(kind,[]) and row["status"]!="retired":
                require(bool(refs),"Required link missing: "+rid+" "+key)
            for ref in refs:
                require(ref in records and (target=="*" or records[ref][0]==target),"Broken reference: "+rid+" -> "+ref)
                if row["status"]!="retired":
                    require(records[ref][1]["status"]!="retired","Active reference to retired record: "+rid+" -> "+ref)
                    if row["status"]=="approved":
                        require(records[ref][1]["status"]=="approved","Approved record depends on unapproved record: "+rid+" -> "+ref)
    return records

def trace(doc):
    records=index(doc)
    rows=[]
    for f in doc["features"]:
        if f["status"]=="retired": continue
        tests=[t for t in doc["tests"] if t["status"]!="retired" and f["id"] in t["features"]]
        for req in f["requirements"]:
            for screen in f["screens"]:
                for test in tests or [None]:
                    rows.append({"requirement":req,"feature":f["id"],"screen":screen,"test":test["id"] if test else "",
                                 "test_result":"NOT RUN","status": "MAPPED" if test else "GAP"})
    covered={r["requirement"] for r in rows if r["test"]}
    gaps=[r["id"] for r in doc["requirements"] if r["status"]!="retired" and r["id"] not in covered]
    orphan_screens=[s["id"] for s in doc["screens"] if s["status"]!="retired" and not any(s["id"] in f.get("screens",[]) for f in doc["features"] if f["status"]!="retired")]
    return rows,sorted(gaps),sorted(orphan_screens)

def compare(before,after):
    a=index(before);b=index(after)
    removed=sorted(a.keys()-b.keys())
    require(not removed,"Deleted stable IDs; retain retired records: "+", ".join(removed))
    changed=[];retired=[];added=sorted(b.keys()-a.keys())
    for rid in sorted(a.keys()&b.keys()):
        require(a[rid][0]==b[rid][0],"Record kind changed: "+rid)
        old,new=a[rid][1],b[rid][1]
        if old["status"]=="retired": require(new==old,"Retired record changed: "+rid)
        if old!=new:
            changed.append(rid)
            if new["status"]=="retired":
                require(nonempty(new.get("retirement_approval_ref")),"Retirement needs explicit approval: "+rid)
                retired.append(rid)
    require(before==after or before["version"]!=after["version"],"Changed canonical content needs a new version")
    # Conservative undirected dependency closure; candidates require source verification.
    edges={rid:set() for rid in b}
    for rid,(kind,row) in list(a.items())+list(b.items()):
        for key in LINKS.get(kind,{}):
            for ref in row.get(key,[]):
                edges[rid].add(ref);edges[ref].add(rid)
    impacted=set(added+changed);front=list(impacted)
    while front:
        for n in edges[front.pop()]-impacted:
            impacted.add(n);front.append(n)
    top_changed=sorted(k for k in set(before)|set(after) if k not in KINDS and before.get(k)!=after.get(k))
    return {"before":before["version"],"after":after["version"],"added":added,"changed":changed,"retired":retired,
            "impacted_candidates":sorted(impacted),"metadata_changes":top_changed,
            "limitations":"Record-link candidates, not verified source dependencies or approval of business changes."}

def markdown_table(rows,fields):
    def cell(x): return str(x).replace("|",r"\|").replace("\n"," ")
    return "| "+" | ".join(fields)+" |\n| "+" | ".join("---" for _ in fields)+" |\n"+"\n".join("| "+" | ".join(cell(r.get(k,"")) for k in fields)+" |" for r in rows)
def csv_bytes(rows,fields):
    f=io.StringIO(newline="")
    w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");w.writeheader()
    for row in rows:
        # Protect spreadsheet consumers against formula injection.
        w.writerow({k: ("'"+str(row.get(k,"")) if str(row.get(k,"")).lstrip().startswith(("=","+","-","@")) else row.get(k,"")) for k in fields})
    return f.getvalue().encode("utf-8")

def implementation_prompt(doc):
    return """# Build the actual application — implementation agent prompt

Use the canonical product.json and approved requirements, rules, workflows, screens,
tests, decisions, constraints and prototype in the authorized product workspace.
This is a production implementation request, not another static HTML mockup.

1. Inspect the actual repository, stack, existing behavior, migrations, deployment
   environment, approved requirements and tests. Do not overwrite existing source.
2. Map every approved requirement to implementation slices, API/data contracts,
   screen actions, server authorization, acceptance cases and evidence. Treat
   proposed rules and open questions as unresolved; obtain owner decisions for
   material architecture, permissions, financial logic, privacy and integrations.
3. Propose the simplest suitable architecture if no stack is approved. Confirm it
   before introducing frameworks, infrastructure or external services. Reuse
   existing approved stack and design tokens. Do not copy simulated role switches,
   synthetic history, localStorage or mock calculations as production controls.
4. Implement real persistence, migration/rollback, transactional integrity,
   authentication, server-side authorization and tenant isolation where applicable,
   validated APIs, audit logging, error handling and actual integration boundaries.
   Use secret management, least privilege and approved test environments.
5. Build vertical slices with real code and tests. Verify negative authorization,
   concurrent/repeated operations, exact financial precision when applicable,
   input validation, recovery, accessibility and performance against approved NFRs.
   No invented regulatory compliance or production readiness.
6. Maintain stable requirement/feature/test IDs. Update canonical records only for
   approved changes, regenerate affected artifacts, and execute protected regression.
7. Deliver runnable source, setup instructions, migrations, API contracts,
   configuration examples without secrets, test commands and actual evidence,
   deployment/rollback plan, remaining blockers and release decision.
8. Do not deploy, use production credentials, publish private data, or certify
   release without separate authorization and applicable human/security review.

Product: """+doc["name"]+"\nVersion: "+doc["version"]+"\nScope: "+doc["scope"]+"\n\nOpen decisions:\n"+ "\n".join("- "+s for s in doc["open_questions"])+"\n"

def build_content(doc,mode,before=None):
    require(mode in MODES,"Invalid delivery mode")
    rows,gaps,orphans=trace(doc)
    header=f'Product: {doc["name"]}\n\nVersion: {doc["version"]} | Status: {doc["status"]} | Classification: {doc["classification"]}\n\nCanonical SHA-256: {sha(encoded(doc))}\n\n'
    tables={kind:markdown_table(doc[kind],["id","text","status",*({"requirements":["priority"],"features":["acceptance"],"screens":["route"],"tests":["precondition","steps","expected","test_type"]}.get(kind,[])),*LINKS.get(kind,{})]) for kind in KINDS}
    content={}
    def add(key,title,body):
        if key in MODES[mode]: content[key+".md"]=("# "+title+"\n\n"+header+body+"\n").encode("utf-8")
    add("brief","Business requirements",doc["objective"]+"\n\n## Scope\n"+doc["scope"]+"\n\n## Open questions\n"+"\n".join("- "+s for s in doc["open_questions"]))
    add("prd","Product requirements",tables["requirements"]+"\n\n## Features\n"+tables["features"])
    add("srs","Software requirements",tables["requirements"]+"\n\n"+tables["rules"]+"\n\n"+tables["features"]+"\n\n"+tables["fields"]+"\n\n"+tables["integrations"])
    for key,title in (("rules","Business rules"),("workflows","Workflow records"),("screens","Screen inventory"),("roles","Role contracts"),("fields","Field dictionary"),("integrations","Integration contracts"),("risks","Risk register"),("decisions","Decision log")):
        add(key,title,tables[key])
    add("backlog","Prioritized backlog",tables["requirements"])
    add("tests","Test definitions — execution NOT RUN",tables["tests"])
    add("rtm","Requirements traceability",markdown_table(rows,["requirement","feature","screen","test","test_result","status"])+"\n\nUnmapped requirements: "+", ".join(gaps)+"\n\nUnmapped screens: "+", ".join(orphans))
    add("walkthrough","Walkthrough and UAT — approval pending",tables["workflows"]+"\n\n"+tables["tests"])
    add("implementation","Application development handoff",implementation_prompt(doc))
    content["product.json"]=encoded(doc)
    if before is not None: content["previous-product.json"]=encoded(before)
    content["traceability.csv"]=csv_bytes(rows,["requirement","feature","screen","test","test_result","status"])
    content["test-cases.csv"]=csv_bytes(doc["tests"],["id","text","status","features","precondition","steps","expected","test_type"])
    content["consistency.json"]=encoded({"status":"GAPS" if gaps or orphans else "STRUCTURALLY_MAPPED","requirement_gaps":gaps,"screen_gaps":orphans,"trace_rows":len(rows),"execution":"NOT RUN","limitations":"Valid IDs and links only; semantic approval, real source behavior and test execution are separate."})
    if before is not None:
        delta=compare(before,doc);content["change-impact.json"]=encoded(delta)
        content["release-notes.md"]=("# Release notes — "+doc["version"]+"\n\nGenerated record changes, not a release approval.\n\n"+"\n".join("## "+k.replace("_"," ").title()+"\n"+"\n".join("- "+v for v in delta[k]) for k in ("added","changed","retired","impacted_candidates","metadata_changes"))+"\n").encode()
    else:
        content["release-notes.md"]=("# Initial artifact snapshot — "+doc["version"]+"\n\nNo prior snapshot provided. No release approval or test execution claimed.\n").encode()
    if mode in ("client-demo","mvp","developer","complete"):
        from design_artifacts import generate as design_generate
        content.update(design_generate(doc))
    if mode in ("project-management","complete"):
        from project_planning import artifacts
        content.update(artifacts(doc,before))
    return content

def portal(content,doc):
    sections=[];nav=[]
    for i,(name,data) in enumerate(sorted(content.items())):
        if not name.endswith(".md"):continue
        nav.append(f'<a href="#a{i}">{html.escape(name)}</a>')
        sections.append(f'<section id="a{i}"><h2>{html.escape(name)}</h2><pre>{html.escape(data.decode())}</pre></section>')
    return ("<!doctype html><html lang='en'><head><meta charset='utf-8'><meta name='viewport' content='width=device-width, initial-scale=1'><title>Private product documents</title><style>body{font:16px system-ui;margin:24px;max-width:1100px;color:#14243b}nav{display:flex;gap:12px;flex-wrap:wrap}pre{white-space:pre-wrap;overflow-wrap:anywhere;background:#f3f5f9;padding:16px}input{padding:10px;width:min(100%,400px)}a{color:#173b69}</style></head><body><h1>"+html.escape(doc["name"])+"</h1><p>Private derived documentation. Tests NOT RUN.</p><label>Search documents <input id='q' type='search'></label><nav>"+"".join(nav)+"</nav>"+"".join(sections)+"<script>document.getElementById('q').addEventListener('input',e=>{for(const s of document.querySelectorAll('section'))s.hidden=!s.textContent.toLowerCase().includes(e.target.value.toLowerCase())})</script></body></html>").encode("utf-8")

def generate(doc,mode,out,before=None):
    out=Path(out)
    require(not out.exists() and not out.is_symlink(),"Output must be new")
    content=build_content(doc,mode,before)
    content["portal.html"]=portal(content,doc)
    manifest={"schema":1,"mode":mode,"version":doc["version"],"canonical_sha256":sha(encoded(doc)),"files":{p:sha(b) for p,b in sorted(content.items())},"status":"GENERATED_NOT_ACCEPTED"}
    out.mkdir(parents=False,exist_ok=False)
    for name,data in content.items(): (out/name).write_bytes(data)
    (out/"manifest.json").write_bytes(encoded(manifest))
    return manifest

def verify(out,doc):
    out=Path(out);manifest=load(out/"manifest.json")
    require(manifest["canonical_sha256"]==sha(encoded(doc)),"Canonical changed; regenerate")
    before_path=out/"previous-product.json"
    # A prior snapshot is intentionally not inferred from a delta.
    before=load(before_path) if before_path.is_file() else None
    expected=build_content(doc,manifest["mode"],before)
    expected["portal.html"]=portal(expected,doc)
    require(manifest.get("version")==doc["version"] and manifest.get("status")=="GENERATED_NOT_ACCEPTED","Manifest metadata differs")
    require(set(expected)==set(manifest["files"]),"Artifact inventory differs")
    for p,data in expected.items():
        require(manifest["files"][p]==sha(data) and (out/p).read_bytes()==data,"Drift: "+p)
    return {"status":"PASSED","scope":"Deterministic artifact consistency only; no semantic or execution certification.","files":len(expected)}

def package(out,dest,attachments=None,product_root=None):
    out=Path(out);dest=Path(dest)
    require(not dest.exists() and not dest.is_symlink(),"ZIP must be new")
    require(not dest.resolve().is_relative_to(out.resolve()),"ZIP must be outside generated folder")
    doc=load(out/"product.json");verify(out,doc)
    names=set(load(out/"manifest.json")["files"])|{"manifest.json"}
    if (out/"previous-product.json").is_file():names.add("previous-product.json")
    # Optional explicitly reviewed files, never copy a whole workspace.
    extra={}
    if attachments is not None:
        require(isinstance(attachments,list) and product_root is not None,"Explicit attachment list and product root required")
        root=Path(product_root).resolve()
        for item in attachments:
            require(isinstance(item,dict) and item.get("approved_private_delivery") is True and nonempty(item.get("approval_ref")),"Attachment approval missing")
            name=item["path"]; rel=Path(name)
            require(not rel.is_absolute() and ".." not in rel.parts and "\\" not in name and all(not part.startswith(".") for part in rel.parts),"Unsafe attachment path")
            require(not any(part.lower() in ("node_modules","credentials","secrets","private_keys") for part in rel.parts),"Disallowed attachment path")
            source=(root/rel).resolve()
            require(source.is_relative_to(root) and source.is_file() and not (root/rel).is_symlink(),"Unsafe attachment")
            arc="product/"+rel.as_posix()
            require(arc not in extra,"Duplicate attachment")
            data=source.read_bytes()
            require(item.get("sha256")==sha(data),"Attachment hash changed: "+name)
            extra[arc]=data
    all_files={name:(out/name).read_bytes() for name in names}
    all_files.update(extra)
    inventory={"status":"PACKAGED_PRIVATE","publication":"NOT AUTHORIZED","files":{k:sha(v) for k,v in sorted(all_files.items())}}
    with zipfile.ZipFile(dest,"x",compression=zipfile.ZIP_DEFLATED) as z:
        for name,data in sorted(all_files.items()):z.writestr(name,data)
        z.writestr("delivery-manifest.json",encoded(inventory))
    return {"status":"PACKAGED_PRIVATE","files":len(all_files)+1,"sha256":sha(dest.read_bytes())}

def main():
    p=argparse.ArgumentParser(description=__doc__)
    sub=p.add_subparsers(dest="cmd",required=True)
    g=sub.add_parser("generate");g.add_argument("product");g.add_argument("out");g.add_argument("--mode",choices=MODES,default="complete");g.add_argument("--before")
    v=sub.add_parser("verify");v.add_argument("product");v.add_argument("out")
    d=sub.add_parser("compare");d.add_argument("before");d.add_argument("after")
    z=sub.add_parser("package");z.add_argument("out");z.add_argument("zip");z.add_argument("--attachments");z.add_argument("--product-root")
    a=p.parse_args()
    try:
        if a.cmd=="generate":
            before=load(a.before) if a.before else None
            result=generate(load(a.product),a.mode,a.out,before)

        elif a.cmd=="verify":result=verify(a.out,load(a.product))
        elif a.cmd=="compare":result=compare(load(a.before),load(a.after))
        else:result=package(a.out,a.zip,load(a.attachments) if a.attachments else None,a.product_root)
        print(json.dumps(result,indent=2));return 0
    except (OSError,ValueError,KeyError,TypeError,AttributeError) as exc:
        print("BLOCKED:",exc,file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
