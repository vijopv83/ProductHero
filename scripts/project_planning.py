#!/usr/bin/env python3
"""Deterministic, input-driven project planning; no invented estimates or approvals."""
from collections import defaultdict
from datetime import date,timedelta
import heapq
import html
import re

from artifact_engine import index, encoded, csv_bytes, require, nonempty, markdown_table

LIMIT=3660
def integer(v,minimum=0,maximum=10**12):
    return type(v) is int and minimum<=v<=maximum

def unique(rows,prefix):
    require(isinstance(rows,list),"Expected "+prefix+" array")
    out={}
    for row in rows:
        require(isinstance(row,dict),"Invalid "+prefix+" record")
        rid=row.get("id")
        require(isinstance(rid,str) and re.fullmatch(prefix+r"-\d{3,}",rid) and rid not in out,"Invalid/duplicate ID: "+str(rid))
        out[rid]=row
    return out

def iso(value):
    require(isinstance(value,str) and re.fullmatch(r"\d{4}-\d{2}-\d{2}",value),"ISO calendar date required")
    return date.fromisoformat(value)

def effort(task):
    if "pert_hours" in task:
        require("hours" not in task,"Use direct OR PERT hours")
        p=task["pert_hours"]
        require(isinstance(p,list) and len(p)==3 and all(integer(x,1,100000) for x in p) and p[0]<=p[1]<=p[2],"Ordered optimistic/likely/pessimistic hours required")
        return (p[0]+4*p[1]+p[2]+5)//6
    require(integer(task.get("hours"),1,100000),"Explicit positive integer effort hours required")
    return task["hours"]

def plan(doc):
    records=index(doc)
    p=doc.get("planning")
    require(isinstance(p,dict) and p.get("schema")==1,"Explicit planning input required")
    require(p.get("status") in ("proposed","approved"),"Planning status required")
    require(p["status"]!="approved" or (doc["status"]=="approved" and nonempty(p.get("approval_ref"))),"Approved plan needs approved scope and plan approval reference")
    require(nonempty(p.get("estimate_basis")),"Estimate basis required")
    require(nonempty(p.get("currency")) and re.fullmatch("[A-Z]{3}",p["currency"]) and integer(p.get("minor_unit_digits"),0,3),"Explicit currency and minor-unit digits required")
    start=iso(p["start_date"])
    weekdays=p.get("working_weekdays")
    require(isinstance(weekdays,list) and weekdays and all(integer(x,0,6) for x in weekdays) and len(weekdays)==len(set(weekdays)),"Working weekdays (0=Monday) required")
    holidays={iso(v) for v in p.get("holidays",[])}
    sprint=p.get("sprint_workdays",10)
    require(integer(sprint,1,60),"Invalid sprint length")
    resources=unique(p.get("resources"),"RES")
    tasks=unique(p.get("tasks"),"TASK")
    require(bool(tasks) and len(tasks)<=1000 and bool(resources),"Need 1-1000 tasks and explicit resources")
    active={k:v for k,v in tasks.items() if v.get("status","planned")!="retired"}
    require(bool(active),"No active tasks")
    for rid,r in resources.items():
        require(nonempty(r.get("name")) and nonempty(r.get("role")) and integer(r.get("hours_per_workday"),1,240) and integer(r.get("cost_minor_per_hour"),0),"Explicit resource capacity and rate required: "+rid)
    fids={x["id"]:x for x in doc["features"] if x["status"]!="retired"}
    tids={x["id"]:x for x in doc["tests"] if x["status"]!="retired"}
    hours={};duration={};deps={};successors=defaultdict(list)
    for tid,t in tasks.items():
        require(t.get("status","planned") in ("planned","retired"),"Invalid task status: "+tid)
        if tid not in active:
            require(nonempty(t.get("retirement_approval_ref")),"Retirement approval required: "+tid)
            continue
        require(nonempty(t.get("name")) and nonempty(t.get("accountable")) and nonempty(t.get("estimate_basis")),"Task name, accountable owner and estimate basis required: "+tid)
        require(t.get("feature") in fids and t.get("resource") in resources,"Unknown feature/resource: "+tid)
        if p["status"]=="approved":
            require(fids[t["feature"]]["status"]=="approved","Approved plan depends on proposed feature")
        for k in ("consulted","informed"):
            require(isinstance(t.get(k,[]),list) and all(nonempty(x) for x in t.get(k,[])),"Invalid RACI: "+tid)
        test_ids=t.get("tests",[])
        require(isinstance(test_ids,list) and all(x in tids and t["feature"] in tids[x]["features"] for x in test_ids) and len(test_ids)==len(set(test_ids)),"Invalid task test mapping: "+tid)
        pred=t.get("depends_on",[])
        require(isinstance(pred,list) and all(x in active and x!=tid for x in pred) and len(pred)==len(set(pred)),"Invalid dependency: "+tid)
        deps[tid]=pred
        for x in pred:successors[x].append(tid)
        cap=resources[t["resource"]]["hours_per_workday"]
        daily=t.get("max_hours_per_workday",cap)
        require(integer(daily,1,cap),"Invalid task daily cap: "+tid)
        hours[tid]=effort(t)
        duration[tid]=(hours[tid]+daily-1)//daily
        require(integer(t.get("priority",100),0,10000),"Invalid priority")
        if "actual" in t:
            a=t["actual"]
            require(isinstance(a,dict) and integer(a.get("percent_complete"),0,100) and integer(a.get("hours"),0) and nonempty(a.get("as_of")) and nonempty(a.get("evidence_ref")),"Actuals require reported progress, effort, date and evidence reference")
            iso(a["as_of"])
            if "cost_minor" in a: require(integer(a["cost_minor"]),"Invalid actual cost")
    # Kahn order and dependency-only CPM (finish-to-start, whole workdays).
    indegree={k:len(v) for k,v in deps.items()}
    ready=[k for k,v in indegree.items() if not v];heapq.heapify(ready);order=[]
    while ready:
        tid=heapq.heappop(ready);order.append(tid)
        for n in successors[tid]:
            indegree[n]-=1
            if not indegree[n]:heapq.heappush(ready,n)
    require(len(order)==len(active),"Circular task dependency")
    es={};ef={}
    for tid in order:
        es[tid]=max((ef[x] for x in deps[tid]),default=0)
        ef[tid]=es[tid]+duration[tid]
    cpm=max(ef.values());ls={};lf={}
    for tid in reversed(order):
        lf[tid]=min((ls[x] for x in successors[tid]),default=cpm)
        ls[tid]=lf[tid]-duration[tid]
    # Resource-constrained calendar: deterministic priority-based daily allocation.
    # Finish-to-start dependencies unlock on the following working day.
    remaining=hours.copy();alloc=defaultdict(list);daily_usage=[];workdays=[];day=start
    for offset in range(LIMIT):
        if day.weekday() in weekdays and day not in holidays:
            wd=len(workdays);workdays.append(day.isoformat())
            done={k for k,v in remaining.items() if not v}
            candidates=[k for k,v in remaining.items() if v and set(deps[k])<=done]
            candidates.sort(key=lambda k:(active[k].get("priority",100),ls[k]-es[k],k))
            used=defaultdict(int)
            for tid in candidates:
                t=active[tid];rid=t["resource"];cap=resources[rid]["hours_per_workday"]
                n=min(remaining[tid],cap-used[rid],t.get("max_hours_per_workday",cap))
                if n:
                    remaining[tid]-=n;used[rid]+=n
                    alloc[tid].append({"day":day.isoformat(),"workday":wd,"hours":n,"sprint":wd//sprint+1})
            for rid,n in sorted(used.items()):
                daily_usage.append({"date":day.isoformat(),"resource":rid,"hours":n,"capacity_hours":resources[rid]["hours_per_workday"]})
            if not any(remaining.values()):break
        day+=timedelta(days=1)
    require(not any(remaining.values()),"Schedule exceeds bounded calendar horizon")
    schedule=[];task_trace=[];raci=[];wbs=[];sprint_alloc=defaultdict(int);budget=[]
    for tid in order:
        t=active[tid];rid=t["resource"];a=alloc[tid];f=fids[t["feature"]]
        cost=hours[tid]*resources[rid]["cost_minor_per_hour"]
        row={"id":tid,"name":t["name"],"feature":t["feature"],"resource":rid,"effort_hours":hours[tid],"estimate_basis":t["estimate_basis"],"estimate_method":"PERT-rounded-up" if "pert_hours" in t else "direct",
             "start":a[0]["day"],"finish":a[-1]["day"],"start_workday":a[0]["workday"],"finish_workday":a[-1]["workday"],
             "nominal_duration_workdays":duration[tid],"cpm_earliest_start":es[tid],"cpm_float_workdays":ls[tid]-es[tid],"cpm_critical":ls[tid]==es[tid],
             "resource_schedule_start_delay_workdays":a[0]["workday"]-es[tid],"cost_minor":cost,"depends_on":deps[tid],
             "actual":t.get("actual"),"allocations":a}
        schedule.append(row)
        wbs.append({"epic":t.get("epic","UNASSIGNED"),"feature":t["feature"],"story":t.get("story","UNASSIGNED"),"task":tid,"name":t["name"],"effort_hours":hours[tid],"resource":rid})
        raci.append({"task":tid,"responsible":resources[rid]["name"],"accountable":t["accountable"],"consulted":t.get("consulted",[]),"informed":t.get("informed",[])})
        for req in f["requirements"]:
            for test in t.get("tests",[]) or [""]:
                task_trace.append({"requirement":req,"feature":f["id"],"task":tid,"test":test,"execution":"NOT RUN"})
        for item in a:sprint_alloc[(item["sprint"],rid)]+=item["hours"]
        budget.append({"item":tid,"kind":"labor","cost_minor":cost})
    other=p.get("other_costs",[])
    require(isinstance(other,list),"Other costs must be array")
    for item in other:
        require(nonempty(item.get("name")) and integer(item.get("cost_minor")),"Explicit additional cost required")
        budget.append({"item":item["name"],"kind":"nonlabor","cost_minor":item["cost_minor"]})
    contingency=p.get("contingency_bps",0)
    require(integer(contingency,0,10000),"Invalid contingency basis points")
    base_cost=sum(x["cost_minor"] for x in budget);buffer=(base_cost*contingency+9999)//10000
    budget.append({"item":"Contingency","kind":"buffer","cost_minor":buffer})
    milestones=[]
    for mid,m in unique(p.get("milestones",[]),"MS").items():
        ids=m.get("tasks")
        require(nonempty(m.get("name")) and nonempty(m.get("acceptance")) and isinstance(ids,list) and ids and all(x in active for x in ids),"Invalid milestone: "+mid)
        finish=max(alloc[x][-1]["day"] for x in ids)
        due=iso(m["due_date"]).isoformat() if m.get("due_date") else None
        milestones.append({"id":mid,"name":m["name"],"tasks":ids,"forecast_finish":finish,"target":due,"target_missed":bool(due and finish>due),"acceptance":m["acceptance"],"acceptance_status":"NOT ASSESSED"})
    raid=[]
    for row in doc["risks"]:
        if row["status"]!="retired":raid.append({"id":row["id"],"kind":"risk","description":row["text"],"owner":row.get("owner","UNASSIGNED"),"status":row["status"]})
    for row in p.get("raid",[]):
        require(isinstance(row,dict) and row.get("kind") in ("risk","assumption","issue","dependency") and all(nonempty(row.get(k)) for k in ("id","description","owner","status")),"Invalid RAID item")
        raid.append(row)
    require(len({x["id"] for x in raid})==len(raid),"Duplicate RAID IDs")
    communication=p.get("communication",[])
    require(isinstance(communication,list) and all(isinstance(x,dict) and all(nonempty(x.get(k)) for k in ("audience","cadence","owner","channel")) for x in communication),"Invalid communications plan")
    feature_gaps=sorted(set(fids)-{t["feature"] for t in active.values()})
    test_gaps=sorted(set(tids)-{x for t in active.values() for x in t.get("tests",[])})
    actuals=[x for x in schedule if x["actual"] is not None]
    return {"status":"PLANNED_WITH_GAPS" if feature_gaps or test_gaps else "CALCULATED_NOT_ACCEPTED","plan_status":p["status"],
            "estimate_basis":p["estimate_basis"],"version":doc["version"],"start":workdays[0],"finish":workdays[-1],"workdays":len(workdays),
            "dependency_only_cpm_workdays":cpm,"effort_hours":sum(hours.values()),"currency":p["currency"],"minor_unit_digits":p["minor_unit_digits"],
            "budget_minor":base_cost+buffer,"contingency_minor":buffer,"feature_gaps":feature_gaps,"test_gaps":test_gaps,
            "actuals_reported":len(actuals),"actual_hours_reported":sum(x["actual"]["hours"] for x in actuals),
            "schedule":schedule,"wbs":wbs,"task_trace":task_trace,"raci":raci,"resource_usage":daily_usage,
            "dependencies":[{"predecessor":pred,"successor":tid,"relationship":"finish-to-start"} for tid in order for pred in sorted(deps[tid])],
            "actual_tracking":[{"task":row["id"],"planned_hours":row["effort_hours"],"actual_hours":row["actual"]["hours"] if row["actual"] else None,"reported_percent_complete":row["actual"]["percent_complete"] if row["actual"] else None,"actual_hours_minus_total_plan":row["actual"]["hours"]-row["effort_hours"] if row["actual"] else None,"as_of":row["actual"]["as_of"] if row["actual"] else None,"evidence_ref":row["actual"]["evidence_ref"] if row["actual"] else None,"status":"REPORTED" if row["actual"] else "NOT REPORTED"} for row in schedule],
            "sprints":[{"sprint":s,"resource":r,"allocated_hours":n,"capacity_hours":min(sprint,len(workdays)-(s-1)*sprint)*resources[r]["hours_per_workday"]} for (s,r),n in sorted(sprint_alloc.items())],
            "milestones":milestones,"budget":budget,"raid":raid,"communication":communication,
            "limitations":"Input-based forecast, not approved commitment. CPM ignores shared-resource contention; deterministic daily allocation is feasible for supplied pools, not an optimal resource-constrained critical path. No individual calendars, probabilistic forecast, automatic actuals or release approval."}

def compare_plans(before,after):
    old_tasks={x["id"]:x for x in before["planning"]["tasks"]}
    new_tasks={x["id"]:x for x in after["planning"]["tasks"]}
    require(set(old_tasks)<=set(new_tasks),"Do not delete task IDs; retain retired tasks with approval")
    for tid,row in old_tasks.items():
        if row.get("status")=="retired":require(new_tasks[tid]==row,"Retired task changed: "+tid)
    old=plan(before);new=plan(after)
    a={x["id"]:x for x in old["schedule"]};b={x["id"]:x for x in new["schedule"]}
    return {"baseline_version":old["version"],"candidate_version":new["version"],"baseline_finish":old["finish"],"candidate_finish":new["finish"],
            "workday_delta":new["workdays"]-old["workdays"],"calendar_finish_delta_days":(iso(new["finish"])-iso(old["finish"])).days,
            "effort_delta_hours":new["effort_hours"]-old["effort_hours"],
            "budget_delta_minor":new["budget_minor"]-old["budget_minor"] if (old["currency"],old["minor_unit_digits"])==(new["currency"],new["minor_unit_digits"]) else None,
            "tasks_added":sorted(b.keys()-a.keys()),"tasks_retired":sorted(a.keys()-b.keys()),
            "affected_schedule":sorted(k for k in a.keys()&b.keys() if a[k]!=b[k]),
            "limitations":"Recomputed forecasts; not approved change or actual schedule variance."}

def gantt(result):
    esc=html.escape;days=result["workdays"];rows=[]
    for t in result["schedule"]:
        left=100*t["start_workday"]/days;width=100*(t["finish_workday"]-t["start_workday"]+1)/days
        rows.append(f'<tr data-critical="{str(t["cpm_critical"]).lower()}"><th scope="row">{esc(t["id"]+" "+t["name"])}{" (CPM critical)" if t["cpm_critical"] else ""}</th><td>{esc(t["resource"])}</td><td>{t["start"]} - {t["finish"]}</td><td>{t["effort_hours"]}</td><td><div class="track"><div class="bar" style="margin-left:{left:.4f}%;width:{width:.4f}%"></div></div></td></tr>')
    return ("<!doctype html><html lang='en'><meta charset='utf-8'><meta name='viewport' content='width=device-width,initial-scale=1'><title>Private project plan</title><style>body{font:16px system-ui;color:#14243b;padding:16px}table{border-collapse:collapse;width:100%;min-width:760px}th,td{padding:9px;border-bottom:1px solid #ccd4df;text-align:left}.track{background:#e5eaf0;height:18px;min-width:180px}.bar{background:#173b69;height:100%}tr[data-critical=true] .bar{background:#a62626}.scroll{overflow:auto}input{padding:8px}</style><h1>Project schedule</h1><p>"+esc(result["start"]+" to "+result["finish"]+" | "+str(days)+" workdays | "+str(result["effort_hours"])+" effort hours | "+result["status"])+"</p><p>Red bars denote dependency-only CPM critical tasks, not a resource-constrained critical path. Bars show task spans, not continuous allocation.</p><label>Search tasks <input id='q' type='search'></label> <label><input id='crit' type='checkbox'> CPM critical only</label><div class='scroll'><table><thead><tr><th>Task</th><th>Resource</th><th>Forecast dates</th><th>Hours</th><th>Working-day timeline</th></tr></thead><tbody>"+"".join(rows)+"</tbody></table></div><script>function filter(){const q=document.getElementById('q').value.toLowerCase(),c=document.getElementById('crit').checked;for(const r of document.querySelectorAll('tbody tr'))r.hidden=!r.textContent.toLowerCase().includes(q)||(c&&r.dataset.critical!=='true')}document.getElementById('q').addEventListener('input',filter);document.getElementById('crit').addEventListener('change',filter)</script></html>").encode("utf-8")

TABLES={"dependencies":"dependency-matrix","actual_tracking":"planned-actual-tracking","wbs":"work-breakdown-structure","schedule":"project-schedule","task_trace":"requirement-task-test-trace","raci":"raci-matrix","resource_usage":"resource-plan","sprints":"sprint-plan","milestones":"milestones","budget":"project-budget","raid":"raid-register","communication":"communication-plan"}
def artifacts(doc,before=None):
    if "planning" not in doc:
        return {"planning-status.json":encoded({"status":"BLOCKED","reason":"No reviewed planning input supplied; provide tasks, effort, dependencies, resource capacity, calendar and rates. No schedule invented."})}
    result=plan(doc);out={"project-plan.json":encoded(result),"gantt.html":gantt(result)}
    for key,name in TABLES.items():
        rows=result[key];fields=sorted({k for row in rows for k in row}) or ["id"]
        flat=[{k:encoded(row[k]).decode().strip() if isinstance(row.get(k),(list,dict)) else row.get(k) for k in fields if k not in ("allocations",)} for row in rows]
        fields=[k for k in fields if k!="allocations"]
        out[name+".csv"]=csv_bytes(flat,fields)
    lines=["# Project plan - "+doc["name"],"","Version: "+doc["version"],"Status: "+result["status"],"Estimate basis: "+result["estimate_basis"],
           "Forecast: "+result["start"]+" to "+result["finish"],"Effort hours: "+str(result["effort_hours"]),"Working days: "+str(result["workdays"]),
           "Dependency-only CPM days: "+str(result["dependency_only_cpm_workdays"]),"Budget: "+str(result["budget_minor"])+" minor units ("+result["currency"]+")",
           "Unmapped features: "+", ".join(result["feature_gaps"]),"Unmapped tests: "+", ".join(result["test_gaps"]),"","## Limitations",result["limitations"]]
    out["project-plan.md"]=("\n".join(lines)+"\n").encode()
    out["project-charter.md"]=("# Project charter - "+doc["name"]+"\n\n## Objective\n"+doc["objective"]+"\n\n## Scope\n"+doc["scope"]+"\n\n## Status\n"+doc["status"]+"; plan "+result["plan_status"]+"\n\n## Milestone acceptance\n"+markdown_table(result["milestones"],["id","name","acceptance","acceptance_status"])+"\n\n## Open decisions\n"+"\n".join("- "+q for q in doc["open_questions"])+"\n").encode()
    out["execute-sprint.md"]=("# Execute a reviewed sprint\n\nUse the sprint-plan allocations and approved work packages, not a forecast as commitment. Confirm sprint goal, scope, capacity and prerequisites with owners. Complete real implementation and acceptance tests; update reported actuals only from evidence. Carry incomplete work explicitly and obtain approval for material replanning. No fabricated velocity or release approval.\n").encode()
    out["execute-project-plan.md"]=("# Execute the approved project plan\n\nRead product.json and project-plan.json. Verify owner approval, scope, estimates, capacity, dependencies and milestones before committing dates. Work only in the authorized product repository. Execute approved task slices in dependency order; confirm prerequisites, implementation and actual tests. Update actual effort/progress only from dated evidence. Report blockers, variance and proposed replan; obtain approval for material changes. Use implementation.md for actual application engineering. Do not deploy or certify release without approval.\n").encode()
    if before is not None and "planning" in before:out["planning-change-impact.json"]=encoded(compare_plans(before,doc))
    return out
