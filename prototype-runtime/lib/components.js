/* Instance-scoped browser helpers. No global IDs or implicit business rules. */
(function(root){
  "use strict";
  const R=root.ProductHeroRuntime;
  const node=(tag,text)=>{const e=document.createElement(tag);if(text!==undefined)e.textContent=String(text);return e;};
  function mountTable(container,{columns,rows=[],onSelect=()=>{},pageSize=10,label="Records"}){
    let data=R.clone(rows),view={query:"",searchKeys:columns.map(c=>c.key),page:1,pageSize,sortKey:null,direction:"asc"};
    const search=node("input");search.className="input";search.type="search";search.setAttribute("aria-label","Search "+label);
    const status=node("p");status.setAttribute("role","status");
    const wrap=node("div");wrap.className="ph-scroll";wrap.tabIndex=0;wrap.setAttribute("aria-label",label+" table");
    const table=node("table");table.className="table ph-table";const head=node("thead"),tr=node("tr"),body=node("tbody");table.append(head,body);head.append(tr);wrap.append(table);
    const prev=node("button","Previous"),next=node("button","Next");for(const b of [prev,next]){b.type="button";b.className="btn";}
    const controls=node("div");controls.className="ph-row";controls.append(prev,next,status);container.replaceChildren(search,wrap,controls);
    const heads=columns.map(c=>{const th=node("th"),btn=node("button",c.label);th.scope="col";btn.type="button";btn.className="ph-sort";th.append(btn);tr.append(th);btn.addEventListener("click",()=>{view.direction=view.sortKey===c.key&&view.direction==="asc"?"desc":"asc";view.sortKey=c.key;view.page=1;render();});return th;});
    const actionHead=node("th","Action");actionHead.scope="col";tr.append(actionHead);
    function render(){
      const result=R.tablePage(data,view);view.page=result.page;body.replaceChildren();
      heads.forEach((th,i)=>{if(view.sortKey===columns[i].key)th.setAttribute("aria-sort",view.direction==="asc"?"ascending":"descending");else th.removeAttribute("aria-sort");});
      for(const row of result.rows){const line=node("tr");for(const c of columns){const td=node("td",row[c.key]??"");if(c.numeric)td.className="ph-num";line.append(td);}const td=node("td"),btn=node("button","Open");btn.type="button";btn.className="btn";btn.setAttribute("aria-label","Open "+String(row.id??"record"));btn.addEventListener("click",()=>onSelect(R.clone(row)));td.append(btn);line.append(td);body.append(line);}
      if(!result.total){const empty=node("tr"),td=node("td","No matching records");td.colSpan=columns.length+1;empty.append(td);body.append(empty);}
      prev.disabled=result.page<=1;next.disabled=result.page>=result.pages;
      status.textContent=result.total+" records · Page "+result.page+" of "+result.pages;
    }
    search.addEventListener("input",()=>{view.query=search.value;view.page=1;render();});
    prev.addEventListener("click",()=>{view.page--;render();});next.addEventListener("click",()=>{view.page++;render();});render();
    return {setRows(rows){data=R.clone(rows);render();},destroy(){container.replaceChildren();}};
  }
  function bindTabs(container){
    const tabs=[...container.querySelectorAll('[role="tab"]')];
    const panels=[...container.querySelectorAll('[role="tabpanel"]')];
    function select(tab,focus=false){const id=tab.getAttribute("aria-controls");if(!panels.some(p=>p.id===id))return;for(const t of tabs){const active=t===tab;t.setAttribute("aria-selected",String(active));t.tabIndex=active?0:-1;}for(const p of panels)p.hidden=p.id!==id;if(focus)tab.focus();}
    const click=e=>{const tab=e.target.closest('[role="tab"]');if(tabs.includes(tab))select(tab);};
    const key=e=>{const i=tabs.indexOf(e.target);if(i<0)return;let j=i;if(e.key==="ArrowRight")j=(i+1)%tabs.length;else if(e.key==="ArrowLeft")j=(i+tabs.length-1)%tabs.length;else if(e.key==="Home")j=0;else if(e.key==="End")j=tabs.length-1;else return;e.preventDefault();select(tabs[j],true);};
    container.addEventListener("click",click);container.addEventListener("keydown",key);
    const first=tabs.find(t=>t.getAttribute("aria-selected")==="true")||tabs[0];if(first)select(first);
    return()=>{container.removeEventListener("click",click);container.removeEventListener("keydown",key);};
  }
  function bindDisclosure(button,panel){
    function render(open){panel.hidden=!open;button.setAttribute("aria-expanded",String(open));}
    const toggle=()=>render(panel.hidden);button.addEventListener("click",toggle);render(!panel.hidden);
    return()=>button.removeEventListener("click",toggle);
  }
  function notify(region,message){region.textContent=String(message);}
  function download(name,text,mime="text/plain"){const url=URL.createObjectURL(new Blob([text],{type:mime}));const a=node("a");a.href=url;a.download=name;a.click();setTimeout(()=>URL.revokeObjectURL(url),1000);}
  function theme(rootElement,value){if(!["light","mono","dark"].includes(value))throw Error("Unknown theme");rootElement.dataset.theme=value;}
  root.ProductHeroComponents=Object.freeze({mountTable,bindTabs,bindDisclosure,notify,download,theme});
})(globalThis);
