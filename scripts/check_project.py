#!/usr/bin/env python3
"""Structural gate only. Baseline must be a prior approved independent snapshot."""
import argparse,json,sys
from pathlib import Path
from html.parser import HTMLParser
class IDs(HTMLParser):
 def __init__(self):super().__init__();self.ids=[]
 def handle_starttag(self,tag,attrs):self.ids.extend(v for k,v in attrs if k=='id')
a=argparse.ArgumentParser();a.add_argument('project');a.add_argument('--baseline',required=True);args=a.parse_args();root=Path(args.project);spec=root/'spec';j=json.loads((spec/'project.json').read_text());base=json.loads(Path(args.baseline).read_text());features=j['features'];errors=[]
def idx(rows,label):
 result={}
 for row in rows:
  k=row['id'];
  if k in result:errors.append('Duplicate '+label+' '+k)
  result[k]=row
 return result
fs=idx(features,'feature');rs=idx(j['requirements'],'requirement');ts=idx(j['tests'],'test');old=idx(base,'baseline');
for k,v in old.items():
 if k not in fs:errors.append('Removed protected feature '+k);continue
 n=fs[k]
 for field in ('status','acceptance','page','requirement'):
  if field in v and n.get(field)!=v[field]:errors.append(f'Protected {field} changed: {k}')
 for field in ('selectors','tests'):
  if not set(v.get(field,[]))<=set(n.get(field,[])):errors.append(f'Protected {field} removed: {k}')
for k,f in fs.items():
 if f.get('requirement') not in rs:errors.append('Missing requirement '+k)
 if not f.get('tests'):errors.append('No tests '+k)
 for t in f.get('tests',[]):
  if t not in ts or ts[t].get('feature')!=k:errors.append('Broken test link '+k+'/'+t)
 path=root/'site'/f['page']
 if not path.is_file():errors.append('Missing page '+f['page']);continue
 parser=IDs();parser.feed(path.read_text());
 if len(set(parser.ids))!=len(parser.ids):errors.append('Duplicate HTML IDs '+f['page'])
 for selector in f['selectors']:
  if selector not in parser.ids:errors.append('Missing selector '+k+'/'+selector)
for k in rs:
 if not any(f['requirement']==k for f in features):errors.append('Unmapped requirement '+k)
for k in ts:
 if not any(k in f['tests'] for f in features):errors.append('Unmapped test '+k)
if json.loads((spec/'features.json').read_text())!=features:errors.append('Derived register out of sync: regenerate docs')
if errors:print('\n'.join(errors));sys.exit(1)
print(f'PASS structural baseline and traceability: {len(fs)} features, {len(rs)} requirements, {len(ts)} tests. Behavior not verified by this check.')
