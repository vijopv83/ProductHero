/* ProductHero prototype runtime. Synthetic local state only, not production RBAC/accounting. */
(function(root,factory){
  const api=factory();
  if(typeof module==="object"&&module.exports) module.exports=api;
  else root.ProductHeroRuntime=api;
})(typeof globalThis!=="undefined"?globalThis:this,function(){
  "use strict";
  const clone=x=>JSON.parse(JSON.stringify(x));
  const own=(o,k)=>Object.prototype.hasOwnProperty.call(o,k);
  function store({initial,validate=()=>true,storage=null,key="ph-demo",version=1}){
    if(!validate(initial)) throw Error("Invalid initial fixture");
    let state=clone(initial), persistent=!!storage, listeners=new Set();
    if(storage){
      try{const raw=storage.getItem(key);if(raw!==null){
        const record=JSON.parse(raw);
        if(record.version===version&&validate(record.state))state=clone(record.state);
      }}catch(_){persistent=false;}
    }
    function get(){return clone(state);}
    function commit(next){
      if(!validate(next))throw Error("Invalid state");
      state=clone(next);
      if(storage&&persistent){try{storage.setItem(key,JSON.stringify({version,state}));}catch(_){persistent=false;}}
      for(const listener of listeners)listener(get());
      return get();
    }
    return Object.freeze({get,replace:commit,update(fn){return commit(fn(get()));},
      reset(){return commit(clone(initial));},subscribe(fn){listeners.add(fn);return()=>listeners.delete(fn);},
      isPersistent(){return persistent;}});
  }
  function transition(record,event,context,rules){
    if(!record||!context||!Array.isArray(rules))return {ok:false,reason:"Invalid workflow input"};
    const matches=rules.filter(r=>r.from===record.state&&r.event===event&&r.roles.includes(context.role));
    if(matches.length!==1)return {ok:false,reason:"Action unavailable for this role/state"};
    const rule=matches[0];
    if(rule.guard){const reason=rule.guard(clone(record),clone(context));if(reason!==true)return {ok:false,reason:typeof reason==="string"?reason:"Validation failed"};}
    return {ok:true,record:{...clone(record),state:rule.to}};
  }
  function appendHistory(history,event,clock=()=>new Date().toISOString()){
    if(!Array.isArray(history)||!event||typeof event.action!=="string")throw Error("Invalid history event");
    return [...clone(history),{...clone(event),at:clock()}];
  }
  function validateFields(values,rules){
    const errors={};
    for(const [field,rule] of Object.entries(rules)){
      const value=own(values,field)?values[field]:undefined;
      const message=rule(value,values);
      if(message!==true)errors[field]=typeof message==="string"?message:"Invalid value";
    }
    return errors;
  }
  function tablePage(rows,{query="",searchKeys=[],sortKey=null,direction="asc",page=1,pageSize=10}={}){
    if(!Number.isInteger(pageSize)||pageSize<1||pageSize>500)throw Error("Invalid page size");
    const q=String(query).trim().toLocaleLowerCase();
    let filtered=rows.filter(r=>!q||searchKeys.some(k=>String(r[k]??"").toLocaleLowerCase().includes(q)));
    if(sortKey!==null){
      const sign=direction==="desc"?-1:1;
      filtered=filtered.map((row,i)=>({row,i})).sort((a,b)=>{
        const x=a.row[sortKey],y=b.row[sortKey];
        let d=0;
        if(x==null&&y!=null)d=1;else if(y==null&&x!=null)d=-1;
        else if(typeof x==="number"&&typeof y==="number")d=x-y;
        else d=String(x??"").localeCompare(String(y??""),undefined,{numeric:true});
        return d*sign||a.i-b.i;
      }).map(x=>x.row);
    }
    const total=filtered.length,pages=Math.max(1,Math.ceil(total/pageSize));
    const current=Math.max(1,Math.min(pages,Number.isInteger(page)?page:1));
    return {rows:clone(filtered.slice((current-1)*pageSize,current*pageSize)),total,pages,page:current};
  }
  function csv(rows,columns){
    function cell(value){
      let s=String(value??"");
      // Text fields beginning with spreadsheet formula syntax are escaped; actual numeric values remain numeric.
      if(typeof value!=="number"&&/^[\s\u0000-\u001f]*[=+\-@]/.test(s))s="'"+s;
      return '"'+s.replace(/"/g,'""')+'"';
    }
    return [columns.map(c=>cell(c.label)).join(","),...rows.map(r=>columns.map(c=>cell(r[c.key])).join(","))].join("\r\n")+"\r\n";
  }
  function readJSON(text,validate){
    const value=JSON.parse(text);if(!validate(value))throw Error("Invalid imported fixture");return clone(value);
  }
  return Object.freeze({clone,store,transition,appendHistory,validateFields,tablePage,csv,readJSON});
});
