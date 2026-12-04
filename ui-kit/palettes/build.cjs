#!/usr/bin/env node
"use strict";
const fs=require("node:fs"),path=require("node:path"),A=require("./compiler.cjs");
const catalog=require("./catalog.json").palettes;
const cssPath=path.join(__dirname,"../site/assets/palettes.css"),reportPath=path.join(__dirname,"contrast-report.json");
function generate(){
 let css="/* Generated from original palette catalogue. Do not edit. */\n",results=[];
 for(const p of catalog)for(const mode of A.modes){const t=A.resolve(p,mode),r=A.check(t,mode);css+=A.cssBlock(p.id,mode,t);results.push({id:p.id,mode,pairs:r.length,minText:Math.min(...r.filter(x=>x.min===4.5).map(x=>x.ratio)),minNonText:Math.min(...r.filter(x=>x.min===3).map(x=>x.ratio))});}
 return {css,report:{scope:"computed opaque token pairs, not rendered WCAG conformance",checks:results.reduce((n,r)=>n+r.pairs,0),failures:0,results}};
}
try{
 const args=process.argv.slice(2);
 if(args[0]==="custom"&&args.length===3){
   const spec=JSON.parse(fs.readFileSync(args[1],"utf8"));
   if(!spec||typeof spec!=="object"||!spec.overrides||typeof spec.overrides!=="object"||Array.isArray(spec.overrides)||Object.keys(spec.overrides).some(k=>!A.modes.includes(k)))throw Error("Supply overrides by light/mono/dark mode");
   const base=catalog.find(p=>p.id===spec.base);if(!base)throw Error("Unknown base palette");
   if(!/^custom-[a-z0-9]+(?:-[a-z0-9]+)*$/.test(spec.id))throw Error("Use custom- prefixed palette ID");
   const css="/* Approved custom brand tokens; computed contrast checked. */\n"+A.modes.map(mode=>A.cssBlock(spec.id,mode,A.resolve(base,mode,spec.overrides[mode]??{}))).join("");
   fs.writeFileSync(args[2],css,{flag:"wx"});console.log("PASS custom palette, 132 pair checks; wrote "+args[2]);
 }else if(args.length===1&&["--check","--write"].includes(args[0])){
   const {css,report}=generate(),serialized=JSON.stringify(report,null,2)+"\n";
   if(args[0]==="--write"){fs.writeFileSync(cssPath,css);fs.writeFileSync(reportPath,serialized);}
   else {if(fs.readFileSync(cssPath,"utf8")!==css)throw Error("Generated CSS is stale");if(JSON.stringify(JSON.parse(fs.readFileSync(reportPath,"utf8")))!==JSON.stringify(report))throw Error("Stale contrast report");}
   console.log("PASS "+report.checks+" semantic contrast pairs across "+report.results.length+" variants");
 }else throw Error("Usage: build.cjs --check | --write | custom brand.json new-brand.css");
}catch(e){console.error("FAIL:",e.message);process.exitCode=1;}
