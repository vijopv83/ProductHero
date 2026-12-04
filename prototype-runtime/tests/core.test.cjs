const assert=require("node:assert/strict");
const R=require("../lib/core.js");
const tests=[];
const test=(name,fn)=>tests.push([name,fn]);
test("storage and reset",()=>{const data=new Map(),storage={getItem:k=>data.get(k)??null,setItem:(k,v)=>data.set(k,v)};const opt={initial:{n:0},validate:s=>Number.isInteger(s.n),storage};const s=R.store(opt);s.update(x=>({n:x.n+1}));assert.equal(R.store(opt).get().n,1);s.reset();assert.equal(R.store(opt).get().n,0);});
test("invalid update rejected and cloned",()=>{const s=R.store({initial:{n:1},validate:x=>Number.isInteger(x.n)});const c=s.get();c.n=5;assert.equal(s.get().n,1);assert.throws(()=>s.replace({n:"bad"}));assert.equal(s.get().n,1);});
test("storage failure safe",()=>{const s=R.store({initial:{n:0},storage:{getItem(){throw Error("blocked")}}});assert.equal(s.isPersistent(),false);s.update(()=>({n:1}));assert.equal(s.get().n,1);});
test("role and state guards",()=>{const rules=[{from:"Draft",event:"submit",roles:["maker"],to:"Submitted"}];const r={state:"Draft"};assert.equal(R.transition(r,"submit",{role:"checker"},rules).ok,false);assert.equal(R.transition(r,"submit",{role:"maker"},rules).record.state,"Submitted");assert.equal(r.state,"Draft");});
test("guard and ambiguous transition",()=>{const rule={from:"Submitted",event:"return",roles:["checker"],to:"Returned",guard:(_,c)=>c.reason?true:"Reason required"};assert.equal(R.transition({state:"Submitted"},"return",{role:"checker",reason:""},[rule]).reason,"Reason required");assert.equal(R.transition({state:"Submitted"},"return",{role:"checker",reason:"x"},[rule,rule]).ok,false);});
test("history immutable",()=>{const a=[];const b=R.appendHistory(a,{action:"submit"},()=>"fixture");assert.equal(a.length,0);assert.equal(b[0].at,"fixture");});
test("field validation",()=>{assert.deepEqual(R.validateFields({a:""},{a:v=>v?true:"Required"}),{a:"Required"});});
test("filter sort and page clamp",()=>{const rows=[{id:1,n:10,name:"A"},{id:2,n:2,name:"A"},{id:3,n:1,name:"B"}];const x=R.tablePage(rows,{query:"a",searchKeys:["name"],sortKey:"n",page:99,pageSize:1});assert.equal(x.total,2);assert.equal(x.rows[0].id,1);assert.equal(x.page,2);assert.equal(rows[0].id,1);});
test("CSV escaping and formula protection",()=>{const csv=R.csv([{a:'=1+1',b:'a"b',c:-3}],[{key:"a",label:"A"},{key:"b",label:"B"},{key:"c",label:"C"}]);assert.ok(csv.includes('"\'=1+1"'));assert.ok(csv.includes('"a""b"'));assert.ok(csv.includes('"-3"'));});
test("JSON validation",()=>{assert.deepEqual(R.readJSON('{"n":1}',x=>x.n===1),{n:1});assert.throws(()=>R.readJSON('{"n":2}',x=>x.n===1));});
for(const [name,fn] of tests){fn();console.log("PASS",name);}
console.log(tests.length+" runtime tests passed");
