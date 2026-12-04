import {readFileSync,existsSync} from "node:fs";
import {createHash} from "node:crypto";
const read=p=>readFileSync(new URL("../"+p,import.meta.url),"utf8");
const html=read("site/index.html"), css=read("site/assets/foundation.css"), js=read("site/assets/workbench.js");
const registry=JSON.parse(read("components.json"));
const ids=[...html.matchAll(/\bid="([^"]+)"/g)].map(x=>x[1]);
const assert=(v,m)=>{if(!v)throw Error(m);};
assert(new Set(ids).size===ids.length,"Duplicate HTML id");
assert(new Set(registry.components.map(c=>c.id)).size===registry.components.length,"Duplicate component ID");
for(const c of registry.components){const name=c.selector.match(/"([^"]+)"/)[1];assert(html.includes('data-component="'+name+'"'),"Missing "+c.id);}
for(const m of js.matchAll(/\$\("([^"]+)"\)/g))assert(ids.includes(m[1]),"Missing JS target "+m[1]);
for(const t of ["light","mono","dark"])assert(css.includes('[data-theme="'+t+'"]'),"Missing theme "+t);
assert(!/(?:src|href)="(?:https?:|\/\/)/i.test(html),"External runtime reference");
const marker=read("site/assets/build-info.js");
const b=JSON.parse(marker.slice(marker.indexOf("{"),marker.lastIndexOf("}")+1).replace(/ready:/g,'"ready":').replace(/version:/g,'"version":'));
if(b.ready){
 const file=new URL("../site/assets/daisyui.css",import.meta.url);assert(existsSync(file),"Missing compiled CSS");const bytes=readFileSync(file);assert(createHash("sha256").update(bytes).digest("hex")===b.sha256,"Compiled CSS hash mismatch");
 const manifest=JSON.parse(read("build-inputs.json")),paths=manifest.files;
 assert(manifest.schema===1&&Array.isArray(paths)&&paths.length&&new Set(paths).size===paths.length&&paths.every(p=>typeof p==="string"&&!p.startsWith("/")&&!p.split("/").includes("..")&&!p.includes("\\")),"Invalid build inputs");
 const sources=createHash("sha256");for(const name of paths){sources.update(name+"\0");sources.update(readFileSync(new URL("../../"+name,import.meta.url)));sources.update("\0");}
 assert(sources.digest("hex")===b.source_sha256,"Compiled CSS source fingerprint stale");
}
console.log("PASS structural: "+registry.components.length+" patterns; 3 themes. daisyUI build "+(b.ready?"recorded":"PENDING")+". Browser NOT RUN.");
