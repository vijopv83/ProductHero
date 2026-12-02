#!/usr/bin/env python3
"""Generate derived Markdown/CSV from one versioned project register."""
import csv,json,sys
from pathlib import Path
p=Path(sys.argv[1] if len(sys.argv)>1 else 'starter'); spec=p/'spec'; j=json.loads((spec/'project.json').read_text()); fs=j['features']; rs=j['requirements']; ts=j['tests']; ver=f"Project: {j['name']} | Version: {j['version']}\n\n"
def write(name,title,body): (spec/name).write_text('# '+title+'\n\n'+ver+body+'\n')
def bullets(xs):return '\n'.join('- '+str(x) for x in xs)
def table(rows,fields):
 def cell(v):return str(v).replace('|','\\|').replace('\n',' ')
 return '| '+' | '.join(fields)+' |\n| '+' | '.join('---' for _ in fields)+' |\n'+'\n'.join('| '+' | '.join(cell(x.get(f,'')) for f in fields)+' |' for x in rows)
def csvout(name,rows,fields):
 with (spec/name).open('w',newline='',encoding='utf-8') as f:
  w=csv.DictWriter(f,fieldnames=fields,extrasaction='ignore');w.writeheader();w.writerows(rows)
write('BRD.md','Business requirements',f"## Objective\n{j['objective']}\n\n## Scope and exclusions\n{j['scope']}\n\n## Actors\n{bullets(j['actors'])}\n\n## Open questions\n{bullets(j['open_questions'])}")
write('PRD.md','Product requirements',f"{j['objective']}\n\n{j['scope']}\n\n## Outcomes\n{bullets(j['success'])}\n\n## Prioritized requirements\n"+table(rs,['id','text','priority','status']))
write('SRS.md','Software requirements',table(rs,['id','text','status'])+'\n\n## Business rules\n'+table(j['rules'],['id','text','feature'])+'\n\n## Workflow\n'+j['workflow']+'\n\n## Field dictionary\n'+bullets(j['fields'])+'\n\n## Nonfunctional requirements\n'+bullets(j['nfrs']))
write('business-rules.md','Business rules',table(j['rules'],['id','text','feature']))
write('workflows.md','Workflow',j['workflow']+'\n\nSee workflows.mmd for the state diagram. The design lab uses a separate illustrative queue.')
write('project-plan.md','Project plan',table(j['milestones'],['name','owner','exit'])+'\n\n## Risks\n'+table(j['risks'],['id','text','owner','mitigation']))
write('decisions.md','Decision log',table(j['decisions'],['id','text','status']))
write('research.md','Evidence and research',bullets(j['sources'])+'\n\n## Open research\n'+bullets(j['open_questions']))
write('test-cases.md','Manual test cases',table(ts,['id','feature','scenario','precondition','steps','expected']))
write('test-plan.md','Test strategy','Execute protected and new browser tests; verify positive, negative, role and theme cases. Review manual accessibility, data/privacy, real business rules and human UAT. Unexecuted tests remain pending.\n\n'+table(ts,['id','scenario','expected']))
rtm=[dict(requirement=f['requirement'],feature=f['id'],screen=f['page'],test=t) for f in fs for t in f['tests']]
write('traceability.md','Requirements traceability',table(rtm,['requirement','feature','screen','test']))
write('walkthrough.md','Walkthrough and UAT','Open site/index.html. Select Client, Developer, Tester, Training or Product manager. Use the approval workflow with synthetic values; reset between tasks. The design lab is a separate component demonstration.\n\n## UAT scenarios\n'+table(ts,['id','scenario','expected'])+'\n\nHuman signoff: pending.')
write('handover.md','Developer and QA handover','Use BRD, PRD, SRS, workflows.mmd, business-rules, DESIGN.md, project-plan, backlog.csv, test-plan, test-cases.csv and traceability.csv. Build CSS with npm run build. Execute browser tests; check release gates. Never publish internal documents to Pages.\n\n## Known limitations\n'+j['scope'])
csvout('test-cases.csv',ts,['id','feature','scenario','precondition','steps','expected']);csvout('traceability.csv',rtm,['requirement','feature','screen','test']);csvout('backlog.csv',rs,['id','text','priority','status']);csvout('risk-register.csv',j['risks'],['id','text','owner','mitigation'])
(spec/'features.json').write_text(json.dumps(fs,indent=2)+'\n');print(f'Generated specifications: {len(rs)} requirements, {len(fs)} features, {len(ts)} manual cases, {len(rtm)} trace links')
