"use strict";
// Deterministic evidence record validation, not authentication of evidence or approvals.
const STATUS=["PASS","PARTIAL","FAIL","NOT TESTED","BLOCKED","INCONCLUSIVE","REVIEW REQUIRED","APPROVED NA"];
const conclusive=new Set(["PASS","PARTIAL","FAIL"]);
const nonempty=x=>typeof x==="string"&&x.trim().length>0;
const need=(v,m)=>{if(!v)throw Error(m);};
const unique=(list,key)=>new Set(list.map(key)).size===list.length;
function assess(catalog,record){
 need(catalog.schema===1&&catalog.categories.length===20,"Invalid catalogue");
 const checks=catalog.categories.flatMap(c=>c.checks.map(x=>({...x,category:c.id,group:c.group})));
 need(checks.length===100&&unique(checks,x=>x.id),"Invalid check IDs");
 need(record.schema===1&&nonempty(record.application)&&nonempty(record.revision)&&nonempty(record.profile)&&nonempty(record.scope)&&nonempty(record.date),"Invalid audit metadata");
 need(Array.isArray(record.plan)&&Array.isArray(record.results)&&Array.isArray(record.gates)&&Array.isArray(record.findings),"Missing record arrays");
 const ids=new Set(checks.map(c=>c.id)),key=x=>JSON.stringify([x.check,x.instance]);
 need(record.plan.length>=100&&record.plan.length<=20000&&unique(record.plan,key),"Plan must include unique atomic instances for every core check");
 need(record.plan.every(x=>ids.has(x.check)&&nonempty(x.instance)&&!x.instance.startsWith("project-scope — expand")),"Unknown check or invalid instance");
 need(checks.every(c=>record.plan.some(p=>p.check===c.id)),"Every core check must have a planned instance");
 const planned=new Set(record.plan.map(key));need(unique(record.results,key)&&record.results.every(r=>planned.has(key(r))&&STATUS.includes(r.status)),"Duplicate, unplanned or invalid result");
 for(const r of record.results){
  if(conclusive.has(r.status))need(nonempty(r.method)&&nonempty(r.evidence)&&nonempty(r.actual),"Conclusive result requires evidence, method and actual");
  if(r.status==="APPROVED NA")need(nonempty(r.reason)&&nonempty(r.approvedBy)&&nonempty(r.approvalRef),"NA requires reason and owner approval");
  if(r.status==="FAIL"||r.status==="PARTIAL")need(["critical","high","medium","low","cosmetic"].includes(r.severity),"Failure/partial requires severity");
  if(r.status==="PARTIAL")need(!["critical","high"].includes(r.severity),"Partial cannot conceal critical/high failure");
 }
 const results=new Map(record.results.map(r=>[key(r),r])),atomic=record.plan.map(p=>({...p,...(results.get(key(p))||{status:"NOT TESTED"})}));
 const severe=x=>["critical","high"].includes(x.severity);
 const core=checks.map(c=>{
  const a=atomic.filter(x=>x.check===c.id),app=a.filter(x=>x.status!=="APPROVED NA");
  let status="APPROVED NA";
  if(app.length){if(app.some(x=>x.status==="FAIL"&&severe(x)))status="FAIL";else if(app.every(x=>x.status==="PASS"))status="PASS";else if(app.every(x=>conclusive.has(x.status)))status=app.every(x=>x.status==="FAIL")?"FAIL":"PARTIAL";else status=app.find(x=>!conclusive.has(x.status)).status;}
  const points=status==="PASS"?1:status==="PARTIAL"?.5:0;
  return {...c,status,points,instances:a,conclusive:app.every(x=>conclusive.has(x.status))};
 });
 const dimensions={};for(const d of ["screen","component","role","workflow","viewport","theme","state","density"]){const named=atomic.filter(x=>x.status!=="APPROVED NA"&&nonempty(x[d]));dimensions[d]={groups:[...new Set(named.map(x=>x[d]))].map(value=>{const items=named.filter(x=>x[d]===value);return {value,applicable:items.length,evaluated:items.filter(x=>conclusive.has(x.status)).length};}),unmapped:atomic.filter(x=>x.status!=="APPROVED NA"&&!nonempty(x[d])).length};}
 const applicable=core.filter(c=>c.status!=="APPROVED NA"),earned=applicable.reduce((n,c)=>n+c.points,0),score=applicable.length?earned/applicable.length*100:null;
 const atomicApp=atomic.filter(x=>x.status!=="APPROVED NA");
 const coverage=applicable.length?applicable.filter(c=>c.conclusive).length/applicable.length*100:0;
 const atomicCoverage=atomicApp.length?atomicApp.filter(x=>conclusive.has(x.status)).length/atomicApp.length*100:0;
 need(unique(record.gates,x=>x.id)&&record.gates.every(g=>catalog.mandatoryGates.includes(g.id)&&["PASS","FAIL","BLOCKED","NOT TESTED"].includes(g.status)),"Unknown or duplicate gate");
 for(const g of record.gates)if(g.status==="PASS"||g.status==="FAIL")need(nonempty(g.evidence)&&nonempty(g.actual),"Gate needs actual evidence");
 const gateStatus=catalog.mandatoryGates.map(id=>record.gates.find(g=>g.id===id)||{id,status:"NOT TESTED"});
 need(unique(record.findings,f=>f.id)&&record.findings.every(f=>nonempty(f.id)&&ids.has(f.check)&&nonempty(f.title)&&["critical","high","medium","low","cosmetic"].includes(f.severity)&&["open","resolved"].includes(f.status)&&nonempty(f.evidence)&&nonempty(f.expected)&&nonempty(f.actual)&& (f.status!=="resolved"||nonempty(f.retestEvidence))),"Invalid finding or missing retest evidence");
 const blockers=record.findings.filter(f=>f.status==="open"&&(f.severity==="critical"||f.severity==="high"&&f.deliveryBlocker!==false)).map(f=>f.id);
 for(const a of atomic)if(a.status==="FAIL"&&severe(a))blockers.push(a.check+"/"+a.instance);
 for(const a of atomic)if(a.status==="FAIL"&&checks.find(c=>c.id===a.check).severity==="critical")blockers.push(a.check+"/"+a.instance+" (critical check)");
 const classification=score===null?"No applicable checks":score>=95?"Eligible for high-fidelity prototype delivery review":score>=85?"Conditional review":score>=70?"Rework required":"Delivery rejected";
 const eligible=score!==null&&score>=95&&coverage===100&&atomicCoverage===100&&!blockers.length&&gateStatus.every(g=>g.status==="PASS");
 return {schema:1,application:record.application,revision:record.revision,date:record.date,scope:record.scope,profile:record.profile,earned,applicable:applicable.length,excluded:100-applicable.length,score,coverage,atomicCoverage,classification,verdict:eligible?"ELIGIBLE FOR DELIVERY REVIEW":"NOT READY",blockers,gateStatus,core,dimensions,findings:record.findings,limitations:"Evidence-record calculation only. Does not authenticate observations, scope completeness, approvals or production readiness."};
}
function compareCapabilities(before,after,decisions=[]){
 function validate(x){need(x.schema===1&&nonempty(x.revision)&&Array.isArray(x.capabilities)&&unique(x.capabilities,c=>c.id)&&x.capabilities.every(c=>nonempty(c.id)&&nonempty(c.contract)),"Invalid capability inventory");}
 validate(before);validate(after);need(before.capabilities.length>0,"Baseline inventory is empty");need(Array.isArray(decisions)&&unique(decisions,d=>d.id),"Invalid decisions");
 const old=new Map(before.capabilities.map(c=>[c.id,c])),next=new Map(after.capabilities.map(c=>[c.id,c]));
 const rows=[...new Set([...old.keys(),...next.keys()])].map(id=>{const a=old.get(id),b=next.get(id),d=decisions.find(x=>x.id===id);
 if(!a)return {id,status:"ADDED"};
 if(b&&a.contract===b.contract)return {id,status:"UNCHANGED CONTRACT — behavior requires regression"};
 const permitted=d&&nonempty(d.approvedBy)&&nonempty(d.approvalRef)&&nonempty(d.reason)&&d.previousContract===a.contract&&d.currentContract===(b?b.contract:null)&&["IMPROVED","INTENTIONALLY MODIFIED","EQUIVALENT","REMOVED WITH APPROVAL"].includes(d.disposition)&&(!b?d.disposition==="REMOVED WITH APPROVAL":d.disposition!=="REMOVED WITH APPROVAL");
 return {id,status:permitted?d.disposition:!b?"UNEXPECTEDLY MISSING":"UNAPPROVED CHANGE"};
 });
 return {before:before.revision,after:after.revision,rows,blocked:rows.some(r=>["UNEXPECTEDLY MISSING","UNAPPROVED CHANGE"].includes(r.status)),limitations:"Declared inventory comparison only; inspect actual source, DOM and execute protected regression. Approval fields are not authenticated."};
}
function compareVisual(before,after){
 function validate(x){need(x.schema===1&&nonempty(x.revision)&&Array.isArray(x.cases)&&x.cases.length&&unique(x.cases,c=>c.id)&&x.cases.every(c=>nonempty(c.id)&&nonempty(c.context)&&/^[a-f0-9]{64}$/.test(c.sha256)),"Invalid screenshot manifest");}
 validate(before);validate(after);const current=new Map(after.cases.map(c=>[c.id,c])),rows=before.cases.map(c=>{const b=current.get(c.id);return {id:c.id,status:!b?"MISSING":c.context!==b.context?"CONTEXT CHANGED":c.sha256===b.sha256?"EXACT MATCH":"CHANGED",before:c.sha256,after:b?.sha256||null};});
 for(const c of after.cases)if(!before.cases.some(b=>b.id===c.id))rows.push({id:c.id,status:"ADDED",after:c.sha256});
 return {rows,requiresReview:rows.some(r=>r.status!=="EXACT MATCH"),limitations:"Exact screenshot hash comparison, no pixel localization or approval. Compare only controlled identical contexts."};
}
function compareHistory(previous,current){
 const signature=a=>JSON.stringify(a.core.flatMap(c=>c.instances.map(i=>({check:i.check,instance:i.instance,screen:i.screen||"",component:i.component||"",role:i.role||"",workflow:i.workflow||"",viewport:i.viewport||"",theme:i.theme||"",state:i.state||"",density:i.density||"",excluded:i.status==="APPROVED NA"}))).sort((a,b)=>JSON.stringify(a).localeCompare(JSON.stringify(b))));
 const comparable=previous.application===current.application&&previous.scope===current.scope&&previous.profile===current.profile&&signature(previous)===signature(current);
 return {comparable,previousRevision:previous.revision,previousDate:previous.date,previousScore:previous.score,previousCoverage:previous.coverage,currentScore:current.score,currentCoverage:current.coverage,scoreDelta:comparable&&previous.score!==null&&current.score!==null?current.score-previous.score:null,coverageDelta:comparable?current.coverage-previous.coverage:null,limitations:comparable?"Matching declared plan and applicability; verify equivalent environment and actual evidence.":"Scope, profile, instance mapping or exclusions differ; no score delta."};
}
function screenMatrix(a){
 const screens=[...new Set(a.core.flatMap(c=>c.instances.map(i=>i.screen).filter(nonempty)))].sort(),categories=[...new Set(a.core.map(c=>c.category))];
 return {categories,rows:screens.map(screen=>({screen,cells:categories.map(category=>{const instances=a.core.filter(c=>c.category===category).flatMap(c=>c.instances).filter(i=>i.screen===screen&&i.status!=="APPROVED NA");const evaluated=instances.filter(i=>conclusive.has(i.status)).length,fail=instances.filter(i=>i.status==="FAIL").length,partial=instances.filter(i=>i.status==="PARTIAL").length,pass=instances.filter(i=>i.status==="PASS").length;return {category,applicable:instances.length,evaluated,fail,partial,pass,status:!instances.length?"UNMAPPED / NA":fail?"FAIL":evaluated<instances.length?"PENDING":partial?"PARTIAL":"PASS"};})})),limitations:"Atomic status heatmap, not independent screen scores. Unmapped/NA does not imply pass."};
}
module.exports={assess,compareCapabilities,compareVisual,compareHistory,screenMatrix};
