"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),os=require("node:os"),path=require("node:path"),{spawnSync}=require("node:child_process");
const root=fs.mkdtempSync(path.join(os.tmpdir(),"ph-audit-")),cli=path.join(__dirname,"ui-audit.cjs");
const run=(expected,...args)=>{const r=spawnSync(process.execPath,[cli,...args],{cwd:root,encoding:"utf8",timeout:15000});assert.equal(r.status,expected,r.stderr||r.stdout);};
try{
 run(0,"template","record.json");const record=JSON.parse(fs.readFileSync(path.join(root,"record.json")));record.application="<script>bad</script>";record.revision="a";record.date="2026-12-04";record.scope="Synthetic";record.plan=record.plan.map(x=>({...x,instance:"review",screen:"Review"}));fs.writeFileSync(path.join(root,"record.json"),JSON.stringify(record));
 run(1,"score","record.json","result.json","report.html");const html=fs.readFileSync(path.join(root,"report.html"),"utf8");assert.ok(html.includes("&lt;script&gt;bad&lt;/script&gt;"));assert.ok(!html.includes("<script>bad</script>"));assert.ok(html.includes("Screen quality heatmap"));assert.equal(JSON.parse(fs.readFileSync(path.join(root,"result.json"))).verdict,"NOT READY");
 run(1,"score","record.json","result2.json","report2.html","record.json");assert.ok(fs.readFileSync(path.join(root,"report2.html"),"utf8").includes("Historical comparison"));run(2,"score","record.json","result.json","report.html");assert.equal(fs.readFileSync(path.join(root,"report.html"),"utf8"),html);
 console.log("PASS native audit CLI, HTML escaping, history and no-overwrite checks");
}finally{fs.rmSync(root,{recursive:true,force:true});}
