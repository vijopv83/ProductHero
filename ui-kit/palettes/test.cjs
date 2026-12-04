"use strict";
const assert=require("node:assert/strict"),A=require("./compiler.cjs"),catalog=require("./catalog.json").palettes;
let count=0;
assert.equal(A.contrast("#000000","#FFFFFF"),21);
assert.equal(A.contrast("#FFFFFF","#FFFFFF"),1);
assert.equal(new Set(catalog.map(p=>p.id)).size,10);
for(const p of catalog)for(const mode of A.modes){const t=A.resolve(p,mode),r=A.check(t,mode);assert.equal(r.length,44);assert.ok(r.every(x=>x.pass));assert.ok(A.cssBlock(p.id,mode,t).includes('[data-theme="'+mode+'"]'));count+=r.length;}
assert.throws(()=>A.resolve(catalog[0],"light",{"base-content":"#FFFFFF"}));
assert.throws(()=>A.resolve(catalog[0],"mono",{accent:"#AA0000"}));
assert.throws(()=>A.resolve(catalog[0],"dark",{unknown:"#FFFFFF"}));
assert.throws(()=>A.resolve(catalog[0],"light",{primary:"url(bad)"}));
assert.throws(()=>A.cssBlock("bad;}", "light", A.resolve(catalog[0],"light")));
const t=A.resolve(catalog[0],"light",{"primary":"#000000","primary-content":"#FFFFFF"});
assert.equal(t.primary,"#000000");assert.equal(t["primary-content"],"#FFFFFF");
console.log("PASS "+count+" preset pairs, custom positive/negative cases and known ratios");
