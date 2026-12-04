#!/usr/bin/env python3
"""Optional native Office/PDF exports of verified generated artifacts."""
import argparse
import json
from pathlib import Path
import sys
from xml.sax.saxutils import escape
from artifact_engine import load,verify,sha,encoded,require

def export(source,out,formats):
    source=Path(source);out=Path(out)
    require(not out.exists() and not out.is_symlink(),"Output must be new")
    doc=load(source/"product.json")
    verify(source,doc)
    files=load(source/"manifest.json")["files"]
    documents=[(name,(source/name).read_text(encoding="utf-8")) for name in sorted(files) if name.endswith(".md")]
    require(formats and set(formats)<= {"docx","xlsx","pdf","pptx"},"Unsupported format")
    out.mkdir(parents=False,exist_ok=False)
    results={}
    for fmt in formats:
        try:
            if fmt=="docx":
                from docx import Document
                d=Document();d.add_heading(doc["name"],0);d.add_paragraph("Version "+doc["version"]+" | Private draft | Verification separate")
                for name,body in documents:
                    d.add_page_break();d.add_heading(name,1)
                    for line in body.splitlines():
                        if line.startswith("# "): d.add_heading(line[2:],2)
                        elif line.startswith("## "): d.add_heading(line[3:],3)
                        else:d.add_paragraph(line)
                target=out/"product-documents.docx";d.save(target)
                reopened=Document(target)
                require(len(reopened.paragraphs)>len(documents),"DOCX readback failed")
            elif fmt=="xlsx":
                from openpyxl import Workbook,load_workbook
                from openpyxl.styles import Font,PatternFill,Alignment
                from openpyxl.utils import get_column_letter
                from artifact_engine import KINDS,trace
                wb=Workbook();wb.remove(wb.active)
                tables=[(k,doc[k]) for k in KINDS]+[("traceability",trace(doc)[0])]
                if "project-plan.json" in files:
                    from project_planning import TABLES
                    plan=load(source/"project-plan.json")
                    tables.extend(("plan_"+key,[{k:v for k,v in row.items() if k!="allocations"} for row in plan[key]]) for key in TABLES)
                for name,rows in tables:
                    ws=wb.create_sheet(name[:31]);cols=list(dict.fromkeys(k for row in rows for k in row)) or ["id"]
                    ws.append(cols)
                    for row in rows:
                        values=[row.get(k,"") for k in cols]
                        ws.append([v if type(v) in (int,float,bool) or v is None else json.dumps(v,ensure_ascii=False) if isinstance(v,(list,dict)) else str(v) for v in values])
                        for cell in ws[ws.max_row]:
                            if isinstance(cell.value,str):cell.data_type="s"
                    for cell in ws[1]:cell.font=Font(bold=True,color="FFFFFF");cell.fill=PatternFill("solid",fgColor="173B69")
                    ws.freeze_panes="A2";ws.auto_filter.ref=ws.dimensions
                    for i,col in enumerate(cols,1):
                        ws.column_dimensions[get_column_letter(i)].width=min(65,max(14,len(col)+3))
                    for row in ws.iter_rows(min_row=2):
                        for cell in row:cell.alignment=Alignment(vertical="top",wrap_text=True)
                target=out/"product-register.xlsx";wb.save(target);check=load_workbook(target,read_only=True)
                require("traceability" in check.sheetnames,"XLSX readback failed")
                if "project-plan.json" in files:
                    require("plan_schedule" in check.sheetnames and "plan_budget" in check.sheetnames,"Planning workbook sheets missing")
                    sheet=check["plan_budget"]; cols=[c.value for c in next(sheet.iter_rows())]
                    require(sum(row[cols.index("cost_minor")].value for row in sheet.iter_rows(min_row=2))==plan["budget_minor"],"Planning budget readback mismatch")
                check.close()
            elif fmt=="pdf":
                from reportlab.lib.pagesizes import A4
                from reportlab.lib.styles import getSampleStyleSheet
                from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,PageBreak
                from pypdf import PdfReader
                # Built-in font subset only; do not silently replace unsupported glyphs.
                for _,body in documents:body.encode("cp1252")
                doc["name"].encode("cp1252")
                styles=getSampleStyleSheet();story=[Paragraph(escape(doc["name"]),styles["Title"]),Paragraph("Private draft; test execution separate",styles["Normal"])]
                for name,body in documents:
                    story.append(PageBreak());story.append(Paragraph(escape(name),styles["Heading1"]))
                    for line in body.splitlines():
                        if not line.strip():story.append(Spacer(1,5));continue
                        style="Heading2" if line.startswith("#") else "BodyText"
                        story.append(Paragraph(escape(line.lstrip("# ")),styles[style]))
                target=out/"product-documents.pdf";SimpleDocTemplate(str(target),pagesize=A4).build(story)
                require(len(PdfReader(target).pages)>0,"PDF readback failed")
            else:
                from pptx import Presentation
                from pptx.util import Inches,Pt
                p=Presentation();p.slide_width=Inches(13.333);p.slide_height=Inches(7.5)
                def slide(title,lines):
                    s=p.slides.add_slide(p.slide_layouts[1]);s.shapes.title.text=title
                    tf=s.placeholders[1].text_frame;tf.clear();tf.word_wrap=True
                    for i,line in enumerate(lines):
                        para=tf.paragraphs[0] if i==0 else tf.add_paragraph();para.text=line;para.font.size=Pt(18)
                slide(doc["name"][:100],["Version "+doc["version"],"Private draft — acceptance separate","Overview; use full specification for implementation"])
                for kind in ("requirements","workflows","screens","risks","decisions"):
                    rows=doc[kind]
                    for start in range(0,len(rows),4):
                        slide(kind.title(),[r["id"]+" — "+r["text"][:200]+("…" if len(r["text"])>200 else "") for r in rows[start:start+4]])
                slide("Open decisions",[s[:200] for s in doc["open_questions"][:4]] or ["No questions recorded; approval remains a separate decision."])
                target=out/"product-overview.pptx";p.save(target)
                require(len(Presentation(target).slides)==len(p.slides),"PPTX readback failed")
            results[fmt]={"status":"CREATED_READBACK_PASSED","file":target.name,"sha256":sha(target.read_bytes())}
        except (ImportError,UnicodeError,OSError,ValueError,KeyError) as exc:
            results[fmt]={"status":"BLOCKED","reason":str(exc)}
    report={"canonical_sha256":sha(encoded(doc)),"formats":results,"limitations":"Native file readback only. Review visual layout, pagination, accessibility and multilingual coverage; PPTX is a summarized overview."}
    (out/"export-report.json").write_bytes(encoded(report))
    return report
def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument("source");p.add_argument("out");p.add_argument("--formats",nargs="+",choices=["docx","xlsx","pdf","pptx"],default=["docx","xlsx","pdf","pptx"]);a=p.parse_args()
    try:
        result=export(a.source,a.out,a.formats);print(json.dumps(result,indent=2));return 0 if all(r["status"]=="CREATED_READBACK_PASSED" for r in result["formats"].values()) else 1
    except (OSError,ValueError,KeyError) as exc:print("BLOCKED:",exc,file=sys.stderr);return 2
if __name__=="__main__":sys.exit(main())
