(() => {
"use strict";
const R=ProductHeroRuntime,C=ProductHeroComponents,$=id=>document.getElementById(id);
const initial={records:[{id:"REQ-001",name:"Synthetic request A",state:"Draft"},{id:"REQ-002",name:"Synthetic request B",state:"Submitted"},{id:"REQ-003",name:"Synthetic request C",state:"Approved"}],history:[]};
const states=["Draft","Submitted","Approved","Returned"];
const validate=s=>s&&Array.isArray(s.records)&&s.records.every(r=>typeof r.id==="string"&&typeof r.name==="string"&&states.includes(r.state))&&new Set(s.records.map(r=>r.id)).size===s.records.length&&Array.isArray(s.history)&&s.history.every(h=>typeof h.action==="string"&&typeof h.at==="string");
let storage=null;try{storage=localStorage;}catch(_){}
const store=R.store({initial,validate,storage,key:"producthero:"+location.pathname+":scenario:v1"});
let selected=null;
const columns=[{key:"id",label:"Reference"},{key:"name",label:"Request"},{key:"state",label:"State"}];
const rules=[{from:"Draft",event:"submit",roles:["maker"],to:"Submitted"},{from:"Returned",event:"submit",roles:["maker"],to:"Submitted"},{from:"Submitted",event:"approve",roles:["checker"],to:"Approved"},{from:"Submitted",event:"return",roles:["checker"],to:"Returned",guard:(_,ctx)=>ctx.reason.trim()?true:"Enter a return reason"}];
const table=C.mountTable($("records"),{columns,label:"Work queue",rows:store.get().records,pageSize:2,onSelect:r=>{selected=r.id;$("reason").value="";renderDetail();C.notify($("feedback"),"Selected "+r.id);}});
function record(){return store.get().records.find(r=>r.id===selected);}
function renderDetail(){const r=record(),role=$("role").value;$("detail-title").textContent=r?r.id+" · "+r.name:"Select a record";$("detail-state").textContent=r?r.state:"No selection";for(const action of ["submit","approve","return"]){$(action).disabled=!r||!rules.some(x=>x.from===r.state&&x.event===action&&x.roles.includes(role));}}
function render(){const s=store.get();table.setRows(s.records);$("all-count").textContent=s.records.length;$("pending-count").textContent=s.records.filter(r=>r.state==="Submitted").length;$("storage-status").textContent=store.isPersistent()?"Synthetic state stored locally":"Storage unavailable; in-memory only";$("history").replaceChildren(...s.history.map(h=>{const li=document.createElement("li");li.textContent=h.at+" · "+h.id+" · "+h.role+" · "+h.action;return li;}));renderDetail();}
function action(event){const r=record();const role=$("role").value;const reason=$("reason").value;const result=R.transition(r,event,{role,reason},rules);if(!result.ok){C.notify($("feedback"),result.reason);return;}store.update(s=>({...s,records:s.records.map(x=>x.id===r.id?result.record:x),history:R.appendHistory(s.history,{id:r.id,role,action:event,reason})}));C.notify($("feedback"),"Simulated state: "+result.record.state);$("reason").value="";}
for(const e of ["submit","approve","return"])$(e).addEventListener("click",()=>action(e));
$("role").addEventListener("change",renderDetail);
const paletteKey="producthero:"+location.pathname+":palette";
const paletteOptions=[...$("palette").options].map(o=>o.value);
function applyPalette(value){if(!paletteOptions.includes(value))return;if(value==="default")delete document.documentElement.dataset.palette;else document.documentElement.dataset.palette=value;$("palette").value=value;}
try{applyPalette(storage?.getItem(paletteKey)||"default");}catch(_){}
$("palette").addEventListener("change",()=>{applyPalette($("palette").value);try{storage?.setItem(paletteKey,$("palette").value);}catch(_){}});
const themeKey="producthero:"+location.pathname+":theme";
try{const saved=storage?.getItem(themeKey);if(["light","mono","dark"].includes(saved)){$("theme").value=saved;C.theme(document.documentElement,saved);}}catch(_){}
$("theme").addEventListener("change",()=>{C.theme(document.documentElement,$("theme").value);try{storage?.setItem(themeKey,$("theme").value);}catch(_){} });
$("export").addEventListener("click",()=>C.download("synthetic-queue.csv",R.csv(store.get().records,columns),"text/csv;charset=utf-8"));
$("reset").addEventListener("click",()=>{$("confirm").returnValue="";$("confirm").showModal();});
function resetScenario(){selected=null;$("reason").value="";store.reset();C.notify($("feedback"),"Synthetic scenario reset.");}
$("confirm").addEventListener("close",()=>{if($("confirm").returnValue==="reset")resetScenario();});
$("reset-demo-now").addEventListener("click",resetScenario);
C.bindTabs($("review-tabs"));C.bindDisclosure($("nav-toggle"),$("navigation"));store.subscribe(render);render();
})();
