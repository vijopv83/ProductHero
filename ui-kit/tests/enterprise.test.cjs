"use strict";
const assert=require("node:assert/strict");
(async()=>{
const mod=await import("../site/assets/enterprise.js"), E=mod.default||globalThis.PHEnterprise;
assert.equal(E.minorUnits("0.10"),"10");
assert.equal(E.minorUnits("123456789012345.67"),"12345678901234567");
assert.equal(E.minorUnits("-0.00"),"0");
assert.equal(E.formatMinor("-105"),"-1.05");
assert.throws(()=>E.minorUnits("1.001"));
assert.throws(()=>E.minorUnits("1e3"));
assert.throws(()=>E.minorUnits("1,000"));
const columns=[{key:"id",label:"ID"},{key:"n",label:"Number"},{key:"state",label:"State"}];
const rows=E.checkedRows([{id:"A",n:2,state:"Draft"},{id:"B",n:1,state:"Draft"},{id:"C",n:3,state:"Done"}],columns);
const p=E.gridPage(rows,columns,{filterKey:"state",filterValue:"Draft",sortKey:"n",pageSize:1,page:99});
assert.equal(p.total,2);assert.equal(p.page,2);assert.equal(p.rows[0].id,"A");assert.equal(rows[0].id,"A");
assert.throws(()=>E.checkedRows([rows[0],rows[0]],columns));
const schema=[{key:"decision",label:"Decision",type:"select",options:["Approve","Return"],required:true},{key:"reason",label:"Reason",type:"text",required:true,when:{field:"decision",equals:"Return"}},{key:"pct",label:"Percent",type:"decimal",min:"0",max:"100",required:true}];
assert.deepEqual(E.validateForm(schema,{decision:"Approve",reason:"hidden",pct:"12.34"}),{ok:true,values:{decision:"Approve",pct:"1234"},errors:{}});
assert.equal(E.validateForm(schema,{decision:"Return",pct:"100.01"}).ok,false);
assert.equal(E.validateForm(schema,{decision:"Other",pct:"0"}).ok,false);
assert.throws(()=>E.validateForm([{key:"constructor",type:"text",label:"bad"}],{}));
console.log("PASS 16 enterprise pure assertions");

})().catch(e=>{console.error(e);process.exitCode=1;});
