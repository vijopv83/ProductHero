/* Original ProductHero enterprise components. Synthetic prototype helpers, not production security or accounting. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.PHEnterprise=api;})(globalThis,function(){
"use strict";
const clone=x=>JSON.parse(JSON.stringify(x));
const own=(x,k)=>Object.prototype.hasOwnProperty.call(x,k);
const keyOK=k=>typeof k==="string"&&/^[A-Za-z][A-Za-z0-9_-]*$/.test(k)&&!["constructor","prototype","__proto__"].includes(k);
const el=(tag,text)=>{const n=document.createElement(tag);if(text!==undefined)n.textContent=String(text);return n;};
function button(text,action,primary=false){const b=el("button",text);b.type="button";b.className=primary?"btn btn-primary":"btn";b.addEventListener("click",action);return b;}
function field(label,control){const wrap=el("label");wrap.className="ph-field";wrap.append(el("span",label),control);return wrap;}
function status(){const p=el("p");p.className="ph-status";p.setAttribute("role","status");return p;}
function group(){const d=el("div");d.className="ph-row";return d;}
function mount(container,children){if(container.childElementCount)throw Error("Mount into empty dedicated container");container.append(...children);}
function minorUnits(value,scale=2){
 if(!Number.isInteger(scale)||scale<0||scale>6)throw Error("Precision must be 0–6");
 const s=String(value).trim();if(!/^-?\d{1,15}(?:\.\d{1,6})?$/.test(s))throw Error("Enter a decimal number without separators");
 const negative=s.startsWith("-"),[whole,frac=""]=s.replace(/^-/,"").split(".");
 if(frac.length>scale)throw Error("Too many decimal places");
 const n=BigInt(whole)*10n**BigInt(scale)+BigInt((frac+"0".repeat(scale)).slice(0,scale)||"0");
 return String(negative?-n:n);
}
function formatMinor(value,scale=2){
 if(!Number.isInteger(scale)||scale<0||scale>6||!/^\-?\d+$/.test(String(value)))throw Error("Invalid minor units");
 const n=BigInt(value),s=(n<0n?-n:n).toString().padStart(scale+1,"0");
 return (n<0n?"-":"")+(scale?s.slice(0,-scale)+"."+s.slice(-scale):s);
}
function checkedRows(rows,columns){
 if(!Array.isArray(columns)||!columns.length||new Set(columns.map(c=>c.key)).size!==columns.length||columns.some(c=>!keyOK(c.key)||typeof c.label!=="string"))throw Error("Invalid columns");
 if(!Array.isArray(rows)||rows.some(r=>!r||typeof r.id!=="string"||!r.id||columns.some(c=>r[c.key]!=null&&!["string","number","boolean"].includes(typeof r[c.key])||typeof r[c.key]==="number"&&!Number.isFinite(r[c.key])))||new Set(rows.map(r=>r.id)).size!==rows.length)throw Error("Unique string row IDs and scalar cells required");
 return clone(rows);
}
function gridPage(rows,columns,{query="",filterKey=null,filterValue="",sortKey=null,descending=false,page=1,pageSize=5}={}){
 if(!Number.isInteger(pageSize)||pageSize<1||pageSize>100)throw Error("Invalid page size");
 const q=String(query).trim().toLowerCase();
 let list=rows.filter(r=>(!filterKey||filterValue===""||String(r[filterKey]??"")===filterValue)&&(!q||columns.some(c=>String(r[c.key]??"").toLowerCase().includes(q))));
 if(sortKey){list=list.map((r,i)=>({r,i})).sort((a,b)=>{const x=a.r[sortKey],y=b.r[sortKey];let v=0;if(x==null&&y!=null)return 1;if(y==null&&x!=null)return -1;if(typeof x==="number"&&typeof y==="number")v=x-y;else v=String(x??"").localeCompare(String(y??""),undefined,{numeric:true});return (descending?-v:v)||a.i-b.i;}).map(x=>x.r);}
 const pages=Math.max(1,Math.ceil(list.length/pageSize)),current=Math.max(1,Math.min(pages,Number.isInteger(page)?page:1));
 return {rows:list.slice((current-1)*pageSize,current*pageSize),total:list.length,pages,page:current};
}
function mountGrid(container,{columns,rows,filterKey=null,pageSize=5,label="Records",onBulk=()=>{}}){
 let data=checkedRows(rows,columns),selected=new Set(),visible=new Set(columns.map(c=>c.key)),view={query:"",filterKey,filterValue:"",pageSize,page:1,sortKey:null,descending:false};
 if(filterKey&&!columns.some(c=>c.key===filterKey))throw Error("Unknown filter field");
 const search=el("input");search.type="search";search.className="input";search.setAttribute("aria-label","Search "+label);
 const toolbar=group(),filter=el("select");filter.className="select";filter.setAttribute("aria-label","Filter "+label);toolbar.append(search);
 function filterOptions(){filter.replaceChildren(new Option("All statuses",""));for(const v of [...new Set(data.map(r=>String(r[filterKey]??"")))].filter(Boolean).sort())filter.add(new Option(v,v));if([...filter.options].some(o=>o.value===view.filterValue))filter.value=view.filterValue;else view.filterValue="";}
 if(filterKey){filterOptions();toolbar.append(filter);}
 const cols=el("details");cols.append(el("summary","Columns"));const choices=group();
 for(const c of columns){const cb=el("input");cb.type="checkbox";cb.checked=true;choices.append(field(c.label,cb));cb.addEventListener("change",()=>{if(!cb.checked&&visible.size===1){cb.checked=true;return;}cb.checked?visible.add(c.key):visible.delete(c.key);if(view.sortKey&&!visible.has(view.sortKey))view.sortKey=null;render();});}cols.append(choices);
 const scroll=el("div");scroll.className="ph-scroll";scroll.tabIndex=0;scroll.setAttribute("aria-label",label+" grid");const table=el("table");table.className="table ph-table";scroll.append(table);
 const footer=group(),msg=status(),prev=button("Previous",()=>{view.page--;render();}),next=button("Next",()=>{view.page++;render();}),bulk=button("Use selected",()=>onBulk(clone(data.filter(r=>selected.has(r.id))))),clear=button("Clear selection",()=>{selected.clear();render();});footer.append(prev,next,bulk,clear,msg);
 mount(container,[toolbar,cols,scroll,footer]);
 function render(){
  const result=gridPage(data,columns,view);view.page=result.page;const head=el("thead"),tr=el("tr"),body=el("tbody"),checkHead=el("th"),all=el("input");all.type="checkbox";all.setAttribute("aria-label","Select current page");all.checked=result.rows.length>0&&result.rows.every(r=>selected.has(r.id));all.indeterminate=result.rows.some(r=>selected.has(r.id))&&!all.checked;all.disabled=!result.rows.length;all.addEventListener("change",()=>{for(const r of result.rows)all.checked?selected.add(r.id):selected.delete(r.id);render();table.querySelector('thead input').focus();});checkHead.append(all);tr.append(checkHead);head.append(tr);
  for(const c of columns.filter(c=>visible.has(c.key))){const th=el("th");th.scope="col";const sort=button(c.label,()=>{view.descending=view.sortKey===c.key&&!view.descending;view.sortKey=c.key;view.page=1;render();[...table.querySelectorAll("thead button")].find(b=>b.dataset.key===c.key)?.focus();});sort.dataset.key=c.key;sort.className="ph-el-sort";if(view.sortKey===c.key)th.setAttribute("aria-sort",view.descending?"descending":"ascending");th.append(sort);tr.append(th);}
  for(const row of result.rows){const line=el("tr"),td=el("td"),cb=el("input");cb.type="checkbox";cb.checked=selected.has(row.id);cb.setAttribute("aria-label","Select "+row.id);cb.addEventListener("change",()=>{cb.checked?selected.add(row.id):selected.delete(row.id);render();[...table.querySelectorAll("tbody input")].find(x=>x.getAttribute("aria-label")==="Select "+row.id)?.focus();});td.append(cb);line.append(td);for(const c of columns.filter(c=>visible.has(c.key))){const cell=el("td",row[c.key]??"");if(c.numeric)cell.className="ph-num";line.append(cell);}body.append(line);}
  if(!result.total){const row=el("tr"),td=el("td","No matching records");td.colSpan=visible.size+1;row.append(td);body.append(row);}
  table.replaceChildren(head,body);prev.disabled=view.page<=1;next.disabled=view.page>=result.pages;bulk.disabled=clear.disabled=!selected.size;msg.textContent=result.total+" records · Page "+view.page+" of "+result.pages+" · "+selected.size+" selected (including other pages/filters)";
 }
 search.addEventListener("input",()=>{view.query=search.value;view.page=1;render();});filter.addEventListener("change",()=>{view.filterValue=filter.value;view.page=1;render();});render();
 return {setRows(nextRows){data=checkedRows(nextRows,columns);selected=new Set([...selected].filter(id=>data.some(r=>r.id===id)));if(filterKey)filterOptions();render();},selectedIds(){return [...selected];},destroy(){container.replaceChildren();}};
}
function mountChoice(container,{label,options,value="",onChange=()=>{}}){
 if(!Array.isArray(options)||options.some(o=>!o||typeof o.value!=="string"||!o.value||typeof o.label!=="string")||new Set(options.map(o=>o.value)).size!==options.length)throw Error("Invalid choices");
 if(value&&!options.some(o=>o.value===value))throw Error("Unknown initial choice");
 const search=el("input"),select=el("select"),msg=status();search.className="input";search.type="search";select.className="select";select.setAttribute("aria-label",label);search.setAttribute("aria-label","Search "+label);let current=value;
 function render(){const q=search.value.trim().toLowerCase(),matches=options.filter(o=>o.label.toLowerCase().includes(q));select.replaceChildren(new Option("Choose…",""));for(const o of options.filter(o=>matches.includes(o)||o.value===current))select.add(new Option(o.label,o.value));select.value=current;msg.textContent=matches.length+" matches"+(current&&!matches.some(o=>o.value===current)?" · current selection retained":"");}
 search.addEventListener("input",render);select.addEventListener("change",()=>{current=select.value;render();onChange(current);});mount(container,[field("Search "+label,search),field(label,select),msg]);render();return {getValue:()=>current,destroy(){container.replaceChildren();}};
}
function validateSchema(schema){if(!Array.isArray(schema)||!schema.length||new Set(schema.map(x=>x.key)).size!==schema.length||schema.some(x=>!keyOK(x.key)||!["text","select","decimal","textarea"].includes(x.type)||typeof x.label!=="string"||(x.type==="select"&&(!Array.isArray(x.options)||x.options.some(o=>typeof o!=="string"||!o)||new Set(x.options).size!==x.options.length))||(x.when&&(!keyOK(x.when.field)||!schema.some(p=>p.key===x.when.field&&!p.when&&p.key!==x.key)))))throw Error("Invalid form schema");}
function validateForm(schema,raw){
 validateSchema(schema);const values={},errors={};for(const f of schema){
  if(f.when&&raw[f.when.field]!==f.when.equals)continue;
  const v=String(raw[f.key]??"").trim();if(!v){if(f.required)errors[f.key]="Required";else values[f.key]="";continue;}
  try{if(f.type==="select"&&!f.options.includes(v))throw Error("Choose a listed value");
   if(f.type==="decimal"){const n=minorUnits(v,f.scale??2);if(f.min!==undefined&&BigInt(n)<BigInt(minorUnits(f.min,f.scale??2)))throw Error("Below minimum");if(f.max!==undefined&&BigInt(n)>BigInt(minorUnits(f.max,f.scale??2)))throw Error("Above maximum");values[f.key]=n;}
   else values[f.key]=v;
  }catch(e){errors[f.key]=e.message;}
 }return {ok:Object.keys(errors).length===0,values,errors};
}
function mountForm(container,{schema,onSubmit=()=>{}}){
 validateSchema(schema);const form=el("form");form.noValidate=true;form.className="ph-stack";const controls=new Map(),msg=status(),errors=el("ul");
 errors.className="ph-el-errors";errors.setAttribute("aria-label","Validation errors");
 for(const f of schema){const c=el(f.type==="select"?"select":f.type==="textarea"?"textarea":"input");c.name=f.key;c.className=f.type==="select"?"select":f.type==="textarea"?"textarea":"input";if(f.type==="decimal")c.inputMode="decimal";if(f.type==="select"){c.add(new Option("Choose…",""));for(const o of f.options)c.add(new Option(o,o));}c.required=!!f.required;const wrap=field(f.label,c);controls.set(f.key,{c,wrap});form.append(wrap);}
 const submit=el("button","Validate and submit");submit.type="submit";submit.className="btn btn-primary";form.append(errors,submit,msg);
 function raw(){return Object.fromEntries([...controls].map(([k,x])=>[k,x.c.value]));}
 function refresh(){const v=raw();for(const f of schema){const x=controls.get(f.key),hidden=!!f.when&&v[f.when.field]!==f.when.equals;x.wrap.hidden=hidden;x.c.disabled=hidden;if(hidden)x.c.removeAttribute("aria-invalid");}}
 form.addEventListener("change",refresh);form.addEventListener("input",refresh);
 form.addEventListener("submit",e=>{e.preventDefault();refresh();const r=validateForm(schema,raw());errors.replaceChildren();for(const [k,x] of controls)x.c.removeAttribute("aria-invalid");if(!r.ok){for(const [k,v] of Object.entries(r.errors)){const x=controls.get(k);x.c.setAttribute("aria-invalid","true");errors.append(el("li",schema.find(f=>f.key===k).label+": "+v));}msg.textContent="Correct the listed fields.";controls.get(Object.keys(r.errors)[0]).c.focus();return;}msg.textContent="Validated synthetic submission.";onSubmit(clone(r.values));});
 mount(container,[form]);refresh();return {reset(){form.reset();errors.replaceChildren();for(const x of controls.values())x.c.removeAttribute("aria-invalid");msg.textContent="";refresh();},destroy(){container.replaceChildren();}};
}
function bindShell(toggle,nav,crumb,links){
 function open(value){nav.hidden=!value;toggle.setAttribute("aria-expanded",String(value));}
 const flip=()=>open(nav.hidden);toggle.addEventListener("click",flip);open(!nav.hidden);
 const entries=[...links];const handlers=entries.map(a=>{const handler=()=>{for(const x of entries)x.removeAttribute("aria-current");a.setAttribute("aria-current","location");crumb.textContent=a.textContent;};a.addEventListener("click",handler);return [a,handler];});
 return ()=>{toggle.removeEventListener("click",flip);for(const [a,h] of handlers)a.removeEventListener("click",h);};
}
return Object.freeze({minorUnits,formatMinor,checkedRows,gridPage,validateForm,mountGrid,mountChoice,mountForm,bindShell});
});
