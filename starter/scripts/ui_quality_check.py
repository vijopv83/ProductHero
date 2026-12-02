#!/usr/bin/env python3
"""Deterministic, heuristic static UI hygiene scanner. Not a UX or accessibility certification."""
from __future__ import annotations
import argparse, json, re, sys
from html.parser import HTMLParser
from pathlib import Path

SEVERITY_ORDER = {"critical": 3, "major": 2, "warning": 1, "info": 0}

class PageParser(HTMLParser):
    def __init__(self, text: str, path: Path):
        super().__init__(convert_charrefs=True)
        self.path=path; self.findings=[]; self.ids=set(); self.labels=set(); self.controls=[]
        self.label_depth=0; self.active=[]; self.heading_stack=[]; self.has_lang=False; self.has_viewport=False
        self.text_parts=[]; self.attrs_by_tag=[]
        self.feed(text)
        self.close()
        for c in self.controls:
            if not (c.get('aria-label') or c.get('aria-labelledby') or c.get('title') or c.get('id') in self.labels or c.get('wrapped_label')):
                self.add('FORM001','major',c.get('line',1),'Form control has no programmatic label.')

    def add(self, rule, severity, line, message):
        self.findings.append({'rule':rule,'severity':severity,'file':str(self.path),'line':line,'message':message})
    def handle_starttag(self, tag, attrs):
        a=dict(attrs); line=self.getpos()[0]
        self.attrs_by_tag.append((tag,a,line))
        if tag=='html' and a.get('lang'): self.has_lang=True
        if tag=='meta' and a.get('name','').lower()=='viewport': self.has_viewport=True
        if a.get('id'): self.ids.add(a['id'])
        if tag=='label':
            if a.get('for'): self.labels.add(a['for'])
            self.label_depth += 1
        if tag in ('input','select','textarea') and a.get('type','').lower()!='hidden':
            c=dict(a); c['line']=line; c['wrapped_label']=self.label_depth>0; self.controls.append(c)
        if tag=='img' and 'alt' not in a and a.get('aria-hidden')!='true' and a.get('role')!='presentation':
            self.add('A11Y001','major',line,'Image has no alt attribute (use alt="" for decorative images).')
        if tag=='button':
            self.active.append({'tag':'button','attrs':a,'line':line,'text':''})
            if 'type' not in a: self.add('HTML001','warning',line,'Button has no explicit type attribute.')
        elif tag=='a':
            self.active.append({'tag':'a','attrs':a,'line':line,'text':''})
            if not a.get('href'): self.add('LINK001','major',line,'Anchor has no href.')
            if a.get('target')=='_blank' and 'noopener' not in a.get('rel','').lower(): self.add('SEC001','major',line,'target="_blank" link should include rel="noopener" (and usually noreferrer).')
        elif tag in ('div','span','li') and ('onclick' in a or 'onkeydown' in a):
            if not (a.get('role') in ('button','link','menuitem','option','checkbox','radio','switch') and a.get('tabindex') is not None):
                self.add('SEM001','major',line,f'Clickable <{tag}> should use a semantic interactive element or a complete accessible role/keyboard contract.')
        if tag=='h1': self.heading_stack.append((1,line))
        elif tag in ('h2','h3','h4','h5','h6'):
            level=int(tag[1])
            if self.heading_stack and level>self.heading_stack[-1][0]+1:
                self.add('A11Y002','warning',line,f'Heading hierarchy skips from h{self.heading_stack[-1][0]} to {tag}.')
            self.heading_stack.append((level,line))
        if a.get('style') and re.search(r'#[0-9a-fA-F]{3,8}\b',a['style']):
            self.add('TOKEN001','warning',line,'Inline raw hex color found; prefer semantic design tokens unless this is a documented exception.')
    def handle_endtag(self, tag):
        if tag=='label' and self.label_depth: self.label_depth-=1
        if tag in ('button','a'):
            for i in range(len(self.active)-1,-1,-1):
                if self.active[i]['tag']==tag:
                    item=self.active.pop(i)
                    name=(item['text'] or '').strip()
                    a=item['attrs']
                    if not (name or a.get('aria-label') or a.get('aria-labelledby') or a.get('title')):
                        self.add('A11Y003','major',item['line'],f'<{tag}> has no accessible name.')
                    break
    def handle_data(self,data):
        self.text_parts.append(data)
        for item in self.active: item['text']+=data

    def finalize(self, text):
        if not self.has_lang: self.add('HTML002','warning',1,'HTML document should declare a lang attribute.')
        if not self.has_viewport: self.add('RESP001','warning',1,'HTML document should include a responsive viewport meta tag.')
        plain=' '.join(self.text_parts).lower()
        for term in ('lorem ipsum','todo:','john doe','click here'):
            if term in plain: self.add('COPY001','warning',1,f'Potential placeholder or vague copy detected: {term!r}.')
        if re.search(r'transition\s*:\s*all\b|\btransition-all\b',text,re.I):
            self.add('MOTION001','warning',1,'Broad transition-all detected; transition only the properties that need motion.')
        if re.search(r'outline\s*:\s*(none|0)\b',text,re.I) and not re.search(r':focus-visible',text,re.I):
            self.add('A11Y004','critical',1,'Focus outline is removed without a visible :focus-visible replacement.')
        if re.search(r'@keyframes|animation\s*:',text,re.I) and 'prefers-reduced-motion' not in text:
            self.add('MOTION002','major',1,'Animation is present without a prefers-reduced-motion alternative.')
        return self.findings

def scan_file(path: Path):
    try: text=path.read_text(encoding='utf-8',errors='replace')
    except OSError as e: return [{'rule':'IO001','severity':'warning','file':str(path),'line':1,'message':str(e)}]
    if path.suffix.lower() not in ('.html','.htm','.css','.js','.mjs','.ts','.tsx','.jsx'):
        return []
    findings=[]
    if path.suffix.lower() in ('.html','.htm'):
        p=PageParser(text,path); findings=p.finalize(text)
    else:
        if re.search(r'transition\s*:\s*all\b|\btransition-all\b',text,re.I): findings.append({'rule':'MOTION001','severity':'warning','file':str(path),'line':1,'message':'Broad transition-all detected; transition only the properties that need motion.'})
        if re.search(r'outline\s*:\s*(none|0)\b',text,re.I) and not re.search(r':focus-visible',text,re.I): findings.append({'rule':'A11Y004','severity':'critical','file':str(path),'line':1,'message':'Focus outline is removed without a visible :focus-visible replacement.'})
        if re.search(r'@keyframes|animation\s*:',text,re.I) and 'prefers-reduced-motion' not in text: findings.append({'rule':'MOTION002','severity':'major','file':str(path),'line':1,'message':'Animation is present without a prefers-reduced-motion alternative.'})
    return findings

def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('paths',nargs='+',help='HTML/CSS/JS files or directories')
    ap.add_argument('--json',action='store_true')
    ap.add_argument('--fail-on',choices=['critical','major','warning','none'],default='critical')
    ap.add_argument('--threshold',type=int,default=0,help='Optional minimum static UI hygiene score; 0 disables score gate')
    args=ap.parse_args()
    targets=[]
    for raw in args.paths:
        p=Path(raw)
        if p.is_dir(): targets.extend(x for x in p.rglob('*') if x.is_file() and x.suffix.lower() in ('.html','.htm','.css','.js','.mjs','.ts','.tsx','.jsx') and not any(part in ('node_modules','.git','dist','vendor') for part in x.parts))
        elif p.is_file(): targets.append(p)
    findings=[]
    for p in sorted(set(targets)): findings.extend(scan_file(p))
    penalties={'critical':10,'major':5,'warning':2,'info':0}
    score=max(0,100-sum(penalties[x['severity']] for x in findings))
    counts={s:sum(1 for f in findings if f['severity']==s) for s in penalties}
    report={'score_type':'static_ui_hygiene_not_usability_or_accessibility_certification','score':score,'grade':'A' if score>=90 else 'B' if score>=80 else 'C' if score>=70 else 'D' if score>=60 else 'F','files_scanned':len(set(targets)),'counts':counts,'findings':findings}
    if args.json: print(json.dumps(report,indent=2))
    else:
        print(f"Static UI hygiene: {score}/100 ({report['grade']}) | files: {report['files_scanned']} | findings: {len(findings)}")
        for f in findings: print(f"[{f['severity'].upper()}] {f['rule']} {f['file']}:{f['line']} — {f['message']}")
        if not findings: print('No findings from the implemented static rules.')
        print('Note: this score is not a UX score, WCAG audit or proof of usability.')
    fail_level=SEVERITY_ORDER.get(args.fail_on,-1)
    failed=any(SEVERITY_ORDER[f['severity']]>=fail_level for f in findings) if args.fail_on!='none' else False
    if args.threshold and score<args.threshold: failed=True
    return 1 if failed else 0

if __name__=='__main__': sys.exit(main())
