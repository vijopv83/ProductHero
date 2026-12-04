"use strict";
const assert=require("node:assert/strict"),fs=require("node:fs"),os=require("node:os"),path=require("node:path"),{spawnSync}=require("node:child_process");
const root=fs.mkdtempSync(path.join(os.tmpdir(),"ph-index-test-"));
const cli=path.join(__dirname,"project-intelligence.cjs");
function run(expected,...args){const r=spawnSync(process.execPath,[cli,args[0],root,...args.slice(1)],{encoding:"utf8",timeout:15000});assert.equal(r.status,expected,r.stderr||r.stdout);return r;}
try{
 fs.writeFileSync(path.join(root,"index.html"),'<script src="app.js"></script><button id="save">REQ-001</button>');
 fs.writeFileSync(path.join(root,"app.js"),'function submit(){document.getElementById("save")}');
 run(0,"build","before","index.html","app.js");
 run(0,"check","before");
 assert.ok(JSON.parse(run(0,"query","before","save").stdout).nodes.length>0);
 run(1,"build","before","index.html","app.js");
 run(1,"build","unsafe","../outside.js");
 fs.writeFileSync(path.join(root,"app.js"),'function submit(){document.getElementById("save")} // changed');
 assert.match(run(1,"check","before").stderr,/STALE/);
 run(0,"build","after","index.html","app.js");
 assert.equal(JSON.parse(run(0,"diff","before","after").stdout).files.added.length,1);
 assert.ok(fs.existsSync(path.join(root,".producthero/intelligence/before.html")));
 if(process.platform!=="win32"){fs.symlinkSync(path.join(root,"app.js"),path.join(root,"linked.js"));assert.match(run(1,"build","linked","linked.js").stderr,/Symlink/);}
 console.log("PASS native index CLI filesystem and freshness checks");
}finally{fs.rmSync(root,{recursive:true,force:true});}
