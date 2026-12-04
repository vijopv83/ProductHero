/* Original ProductHero local lexical index. Not an AST, runtime or proof of coverage. */
"use strict";
const path=require("node:path").posix;
const LIMITS=Object.freeze({files:200,bytes:16*1024*1024,perFile:2*1024*1024,nodes:12000,edges:24000});
const TRACE=/\b(?:REQ|BR|WF|UI|F|TC|DEC|CR|RISK)-[A-Za-z0-9]+(?:-[A-Za-z0-9]+)*\b/g;
const validPath=p=>typeof p==="string"&&p.length<=240&&!p.includes("\\")&&!p.startsWith("/")&&!p.split("/").some(s=>!s||s==="."||s===".."||s.startsWith(".")||/^(node_modules|vendor|dist|build|coverage|secrets?|credentials?|keys?|private|fixtures?|data|uploads?|logs?|exports?)$/i.test(s)||/secret|credential|password|token|\.env|\.pem|\.key/i.test(s))&&/^[A-Za-z0-9_./ -]+\.(html?|m?js|cjs|css|md|py|json)$/i.test(p);
function build(files){
 if(!Array.isArray(files)||files.length<1||files.length>LIMITS.files)throw Error("Invalid file count");
 const nodes=new Map(),edges=new Map(),seen=new Set(),refs=[],ids=new Map(),unresolved=[];
 function node(id,kind,label,file,line){if(!nodes.has(id)){if(nodes.size>=LIMITS.nodes)throw Error("Node budget exceeded; narrow selection");nodes.set(id,{id,kind,label,file,line});}return id;}
 function edge(from,to,relation,confidence,file,line){const key=JSON.stringify([from,to,relation,file,line]);if(!edges.has(key)){if(edges.size>=LIMITS.edges)throw Error("Edge budget exceeded; narrow selection");edges.set(key,{from,to,relation,confidence,file,line});}}
 function issue(file,line,reason){if(unresolved.length<200)unresolved.push({file,line,reason});}
 for(const f of files){if(!validPath(f.path)||seen.has(f.path)||typeof f.text!=="string"||!/^[a-f0-9]{64}$/.test(f.sha256))throw Error("Invalid/duplicate source record");seen.add(f.path);node("file:"+f.path,"file",f.path,f.path,1);}
 for(const f of files){
  const file=f.path,source="file:"+file,ext=path.extname(file).toLowerCase(),lines=f.text.split(/\r?\n/);
  for(let i=0;i<lines.length;i++){const s=lines[i],line=i+1;
   for(const m of s.matchAll(TRACE)){const id=node("trace:"+m[0],"trace-id",m[0],null,null);edge(source,id,"mentions","LEXICAL",file,line);}
   if(/^\.html?$/.test(ext)){
    for(const m of s.matchAll(/\bid\s*=\s*["']([A-Za-z_][\w:-]{0,127})["']/g)){const id=node("html-id:"+file+":"+line+":"+m.index,"html-id",m[1],file,line);if(!ids.has(m[1]))ids.set(m[1],[]);ids.get(m[1]).push(id);edge(source,id,"contains-candidate","LEXICAL",file,line);}
    for(const m of s.matchAll(/\b(?:src|href)\s*=\s*["']([^"'\s<>]+)["']/g)){
     const raw=m[1];if(raw.startsWith("#")||/^(?:[a-z]+:|\/)/i.test(raw))continue;
     const dest=path.normalize(path.join(path.dirname(file),raw.split(/[?#]/)[0]));if(seen.has(dest))edge(source,"file:"+dest,"references-local-path","LEXICAL",file,line);else issue(file,line,"Local path outside indexed set or unresolved");
    }
   }
   if(/\.(?:html?|m?js|cjs)$/.test(ext)){
    for(const m of s.matchAll(/\bfunction\s+([A-Za-z_$][\w$]{0,127})\s*\(/g)){const id=node("function:"+file+":"+line+":"+m.index,"function-candidate",m[1],file,line);edge(source,id,"contains-candidate","LEXICAL",file,line);}
    for(const m of s.matchAll(/(?:\bgetElementById|\$)\s*\(\s*["']([A-Za-z_][\w:-]{0,127})["']\s*\)|\bquerySelector\s*\(\s*["']#([A-Za-z_][\w:-]{0,127})["']\s*\)/g))refs.push({source,file,line,label:m[1]||m[2],kind:"dom-reference"});
   }
   if(ext===".css")for(const m of s.matchAll(/#([A-Za-z_][\w:-]{0,127})\s*(?=[,{])/g))refs.push({source,file,line,label:m[1],kind:"css-selector"});
   if(/\.(?:m?js|cjs)$/.test(ext))for(const m of s.matchAll(/(?:\bfrom\s*|\bimport\s*|\brequire\s*\(\s*)["'](\.[^"'\s]+)["']/g)){const dest=path.normalize(path.join(path.dirname(file),m[1]));if(seen.has(dest))edge(source,"file:"+dest,"references-import-path","LEXICAL",file,line);else issue(file,line,"Import not resolved in selected files");}
  }
 }
 for(const r of refs){const matches=ids.get(r.label)||[];if(!matches.length)issue(r.file,r.line,"DOM reference not resolved");else{if(matches.length>1)issue(r.file,r.line,"Ambiguous DOM reference");for(const id of matches)edge(r.source,id,r.kind,"INFERRED",r.file,r.line);}}
 return {schema:1,scope:"explicit allowlist; lexical candidates, not complete dependencies",files:files.map(f=>({path:f.path,sha256:f.sha256})).sort((a,b)=>a.path.localeCompare(b.path)),nodes:[...nodes.values()],edges:[...edges.values()],unresolved,limitations:["No AST, call graph, dynamic resolution or semantic document interpretation","Trace IDs are mentions, not proven requirement/test relationships","Comments, strings and multiline syntax can cause false positives/negatives","Unindexed and missing edges are unknown, not unaffected","No security or test coverage guarantee"]};
}
function query(g,term,{hops=1,limit=80}={}){
 if(typeof term!=="string"||!term.trim()||term.length>200||!Number.isInteger(hops)||hops<0||hops>3||!Number.isInteger(limit)||limit<1||limit>200)throw Error("Invalid query bounds");
 const q=term.toLowerCase(),matches=g.nodes.filter(n=>n.id.toLowerCase()===q||n.label.toLowerCase()===q),seeds=matches.length?matches:g.nodes.filter(n=>n.label.toLowerCase().includes(q));
 const selected=new Set(seeds.slice(0,limit).map(n=>n.id));let truncated=seeds.length>limit;
 for(let h=0;h<hops;h++){const prev=new Set(selected);for(const e of g.edges){if(prev.has(e.from)||prev.has(e.to)){for(const id of [e.from,e.to])if(!selected.has(id)){if(selected.size<limit)selected.add(id);else truncated=true;}}}}
 const edges=g.edges.filter(e=>selected.has(e.from)&&selected.has(e.to));return {term,matched:seeds.length,hops,truncated:truncated||edges.length>400,nodes:g.nodes.filter(n=>selected.has(n.id)),edges:edges.slice(0,400),unresolvedCount:g.unresolved.length,warning:"Inspect actual source and protected regressions; bounded neighborhood is not complete impact or coverage."};
}
function diff(a,b){const changes=(x,y,key)=>{const old=new Set(x.map(key)),next=new Set(y.map(key));return {added:[...next].filter(k=>!old.has(k)),removed:[...old].filter(k=>!next.has(k))};};return {files:changes(a.files,b.files,x=>x.path+":"+x.sha256),nodes:changes(a.nodes,b.nodes,x=>x.id),edges:changes(a.edges,b.edges,x=>JSON.stringify([x.from,x.to,x.relation,x.file,x.line])),warning:"Lexical diff only; moved lines may appear removed/added. Compare actual behavior."};}
module.exports={LIMITS,validPath,build,query,diff};
