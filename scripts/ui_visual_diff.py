#!/usr/bin/env python3
"""Compare local, hash-verified screenshot PNGs. Never update baseline or approve differences."""
import argparse,hashlib,json,re,sys,html
from pathlib import Path
def load(manifest):
    from PIL import Image
    m=json.loads(manifest.read_text(encoding="utf-8"))
    if m.get("schema")!=1 or not m.get("revision") or not isinstance(m.get("cases"),list) or not 1<=len(m["cases"])<=100: raise ValueError("Invalid manifest")
    root=manifest.parent.resolve();data={}
    for c in m["cases"]:
        id=c["id"];name=c["image"]
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}",id) or id in data or not isinstance(c["context"],str) or not c["context"].strip() or not re.fullmatch(r"[a-f0-9]{64}",c["sha256"]) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_-]{0,63}\.png",name): raise ValueError("Invalid case")
        path=root/name
        if path.is_symlink() or path.resolve().parent!=root or not path.is_file() or path.stat().st_size>30_000_000: raise ValueError("Unsafe or missing screenshot")
        if hashlib.sha256(path.read_bytes()).hexdigest()!=c["sha256"]: raise ValueError("Screenshot hash mismatch: "+id)
        with Image.open(path) as im:
            if im.format!="PNG" or im.width*im.height>12_000_000 or im.mode not in ("RGB","RGBA"): raise ValueError("Unsupported screenshot")
        data[id]=(c,path)
    return m["revision"],data
def compare(before,after,out):
    from PIL import Image,ImageChops
    rev_a,a=load(before);rev_b,b=load(after)
    out.mkdir(exist_ok=False)
    rows=[]
    for id in sorted(a.keys()|b.keys()):
        row={"id":id}
        if id not in a: row["status"]="ADDED"
        elif id not in b: row["status"]="MISSING"
        elif a[id][0]["context"]!=b[id][0]["context"]: row["status"]="CONTEXT CHANGED"
        else:
            with Image.open(a[id][1]) as ia,Image.open(b[id][1]) as ib:
                if ia.size!=ib.size: row["status"]="DIMENSIONS CHANGED"
                else:
                    x,y=ia.convert("RGBA"),ib.convert("RGBA");d=ImageChops.difference(x,y);mask=d.getchannel(0)
                    for band in (1,2,3): mask=ImageChops.lighter(mask,d.getchannel(band))
                    mask=mask.point(lambda v:255 if v else 0)
                    changed=mask.histogram()[255];total=x.width*x.height
                    row.update(status="CHANGED" if changed else "EXACT PIXELS",changed_pixels=changed,total_pixels=total,percent=100*changed/total,bounds=mask.getbbox())
                    if changed:
                        diff=Image.composite(Image.new("RGB",x.size,"#d72638"),y.convert("RGB"),mask)
                        for label,im in (("before",x),("after",y),("diff",diff)):
                            name=id+"-"+label+".png";im.save(out/name);row[label]=name
        rows.append(row)
    report={"schema":1,"before":rev_a,"after":rev_b,"rows":rows,"requires_review":any(r["status"]!="EXACT PIXELS" for r in rows),"limitations":"Exact pixel comparison for declared matching contexts; no perceptual tolerance, no automatic approval."}
    (out/"visual-results.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    parts=["<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width'><title>Visual regression</title><style>body{font:16px system-ui;margin:24px}img{max-width:100%;border:1px solid #777}figure{margin:8px}.images{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,240px),1fr))}</style><h1>Visual regression</h1><p>Review required for every difference; baseline is unchanged.</p>"]
    for r in rows:
        parts.append("<section><h2>"+html.escape(r["id"]+" — "+r["status"])+"</h2>")
        if "percent" in r: parts.append("<p>"+str(r["changed_pixels"])+" pixels changed ("+f'{r["percent"]:.4f}'+"%)</p>")
        if "diff" in r: parts.append("<div class='images'>"+"".join("<figure><figcaption>"+k+"</figcaption><img alt='"+k+" screenshot' src='"+r[k]+"'></figure>" for k in ("before","after","diff"))+"</div>")
        parts.append("</section>")
    (out/"visual-report.html").write_text("".join(parts)+"</html>",encoding="utf-8")
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("before",type=Path);p.add_argument("after",type=Path);p.add_argument("out",type=Path);a=p.parse_args()
    try: return 1 if compare(a.before,a.after,a.out)["requires_review"] else 0
    except (OSError,ValueError,KeyError,TypeError,ImportError) as e: print("BLOCKED / INVALID:",e,file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
