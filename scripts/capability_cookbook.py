#!/usr/bin/env python3
"""Verify complete documentation coverage and build a searchable offline cookbook."""
import argparse
import html
import json
from pathlib import Path
import re
import sys
ROOT=Path(__file__).resolve().parents[1]
def build(root=ROOT):
    caps=json.loads((root/"capabilities/registry.json").read_text())["capabilities"]
    coverage=json.loads((root/"examples/capability-coverage.json").read_text())
    cookbook=(root/"examples/capability-cookbook.md").read_text()
    scenario=(root/"evals/capability-evals.md").read_text()
    ids=[c["id"] for c in caps]
    if [c["id"] for c in coverage]!=ids:raise ValueError("Coverage inventory mismatch")
    headings=re.findall(r"^## (CAP-\d+) — (.+)$",cookbook,re.M)
    if headings!=[(c["id"],c["name"]) for c in caps]:raise ValueError("Cookbook inventory mismatch")
    sections=re.split(r"(?m)^## CAP-\d+ — .+\n",cookbook)[1:]
    articles=[]
    for cap,row,body in zip(caps,coverage,sections):
        for key in ("id","name","module","contract","sources"):
            if row[key]!=cap[key]:raise ValueError("Stale coverage: "+cap["id"]+" "+key)
        sid=cap["scenario"]["id"]
        if row["scenario"]!=sid or ("| "+sid+" |") not in scenario:raise ValueError("Scenario missing: "+sid)
        if cap["contract"] not in body or "**Try:**" not in body or "**Expected:**" not in body:raise ValueError("Missing contract or prompt: "+cap["id"])
        for source in cap["sources"]:
            path=(root/source["path"]).resolve()
            if not path.is_relative_to(root.resolve()) or not path.is_file() or source["path"] not in body:raise ValueError("Missing source: "+source["path"])
        articles.append('<article><h2>'+html.escape(cap["id"]+" — "+cap["name"])+'</h2><p>'+html.escape(cap["module"])+'</p><pre>'+html.escape(body.strip())+'</pre></article>')
    return ('<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>ProductHero cookbook</title><style>body{font:16px system-ui;max-width:1000px;margin:20px auto;padding:12px;color:#14243b}article{border:1px solid #c8d2df;border-radius:8px;padding:12px;margin:16px 0}pre{font:inherit;white-space:pre-wrap;overflow-wrap:anywhere}input{padding:12px;width:min(90%,560px)}[hidden]{display:none}</style><h1>ProductHero capability cookbook</h1><p>Suggested exercises, not executed independent behavioral evaluations.</p><label>Search capability, domain or prompt <input type="search" id="q"></label><p id="count" role="status"></p>'+''.join(articles)+'<script>const a=[...document.querySelectorAll("article")],q=document.getElementById("q");function filter(){let n=0;for(const e of a){e.hidden=!e.textContent.toLowerCase().includes(q.value.toLowerCase());if(!e.hidden)n++}document.getElementById("count").textContent=n+" matching capabilities"}q.addEventListener("input",filter);filter()</script></html>').encode(),len(ids)
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("--out",type=Path);a=p.parse_args()
    try:
        data,n=build()
        if a.out:
            with a.out.open("xb") as f:f.write(data)
        print(f"PASS {n} capability contracts mapped to source and cookbook exercises; behavioral execution separate.")
    except (ValueError,OSError,KeyError) as exc:print("FAIL:",exc,file=sys.stderr);return 1
    return 0
if __name__=="__main__":sys.exit(main())
