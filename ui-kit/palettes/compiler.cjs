/* Original ProductHero palette compiler. Pure functions; no browser/network dependency. */
(function(root,factory){const api=factory();if(typeof module==="object"&&module.exports)module.exports=api;else root.PHPalettes=api;})(globalThis,function(){
"use strict";
const modes=["light","mono","dark"],surfaces=["base-100","base-200","base-300"],roles=["primary","secondary","accent","neutral","info","success","warning","error"];
const keys=[...surfaces,"base-content",...roles.flatMap(r=>[r,r+"-content"]),"muted","line","focus"];
const valid=v=>typeof v==="string"&&/^#[0-9a-f]{6}$/i.test(v);
function rgb(hex){if(!valid(hex))throw Error("Expected six-digit hex: "+hex);return [1,3,5].map(i=>parseInt(hex.slice(i,i+2),16));}
function lum(hex){return rgb(hex).map(v=>{v/=255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;}).reduce((a,v,i)=>a+v*[.2126,.7152,.0722][i],0);}
function contrast(a,b){const x=lum(a),y=lum(b);return (Math.max(x,y)+.05)/(Math.min(x,y)+.05);}
function mix(a,b,t){const y=rgb(b);return "#"+rgb(a).map((v,i)=>Math.round(v+(y[i]-v)*t).toString(16).padStart(2,"0")).join("").toUpperCase();}
function fit(seed, backgrounds, target, toward){for(let i=0;i<=100;i++){const v=mix(seed,toward,i/100);if(backgrounds.every(b=>contrast(v,b)>=target))return v;}throw Error("Cannot fit "+seed);}
function ink(bg){return contrast(bg,"#111111")>=contrast(bg,"#FFFFFF")?"#111111":"#FFFFFF";}
function derive(p,mode){
 if(!modes.includes(mode)||p.colors.length!==5||!p.colors.every(valid))throw Error("Invalid palette");
 const dark=mode==="dark",mono=mode==="mono",toward=dark?"#FFFFFF":"#000000";
 const [a,b,c,d,e]=p.colors;
 // Raw swatches are retained; semantic roles are adjusted for readable contrast.
 const base=mono?["#FFFFFF","#EEEEEE","#DDDDDD"]:dark?[mix(a,"#000000",.65),mix(a,"#000000",.82),mix(a,"#FFFFFF",.12)]:[mix(e,"#FFFFFF",.85),mix(b,"#FFFFFF",.75),mix(b,"#FFFFFF",.55)];
 const t=Object.fromEntries(surfaces.map((s,i)=>[s,base[i]]));
 t["base-content"]=fit(mono?"#111111":dark?e:a,base,4.7,toward);
 t.muted=fit(mono?"#454545":dark?b:d,base,4.7,toward);
 t.line=fit(mono?"#777777":d,base,3.2,toward);
 const seeds=mono?["#111111","#454545","#333333","#333333","#222222","#111111","#333333","#111111"]:[a,d,c,a,"#2463AE","#23764F","#976000","#AF3030"];
 roles.forEach((role,i)=>{t[role]=fit(seeds[i],base,4.7,toward);t[role+"-content"]=ink(t[role]);});
 t.focus=fit(mono?"#111111":c,base,3.2,toward);
 return t;
}
function pairs(){const out=[];for(const bg of surfaces){for(const fg of ["base-content","muted",...roles])out.push({fg,bg,min:4.5});for(const fg of ["line","focus"])out.push({fg,bg,min:3});}for(const bg of roles)out.push({fg:bg+"-content",bg,min:4.5});return out;}
function check(tokens,mode){
 if(!tokens||Object.keys(tokens).length!==keys.length||keys.some(k=>!valid(tokens[k])))throw Error("Missing, unknown or invalid semantic tokens");
 if(mode==="mono"&&keys.some(k=>new Set(rgb(tokens[k])).size!==1))throw Error("Mono must remain grayscale");
 return pairs().map(p=>({...p,ratio:contrast(tokens[p.fg],tokens[p.bg]),pass:contrast(tokens[p.fg],tokens[p.bg])>=p.min}));
}
function resolve(p,mode,overrides={}){
 if(!overrides||typeof overrides!=="object"||Array.isArray(overrides)||Object.keys(overrides).some(k=>!keys.includes(k)||!valid(overrides[k])))throw Error("Unknown or invalid override token");
 const tokens={...derive(p,mode),...overrides};const report=check(tokens,mode);
 if(report.some(r=>!r.pass))throw Error("Contrast failure: "+report.filter(r=>!r.pass).map(r=>r.fg+"/"+r.bg+" "+r.ratio.toFixed(2)).join(", "));
 return tokens;
}
function cssBlock(id,mode,tokens){
 if(!/^[a-z][a-z0-9-]*$/.test(id)||!modes.includes(mode))throw Error("Invalid palette id/mode");
 if(check(tokens,mode).some(r=>!r.pass))throw Error("Invalid palette contrast");
 return 'html[data-palette="'+id+'"][data-theme="'+mode+'"] {\n'+keys.map(k=>"  --"+(["muted","line","focus"].includes(k)?"ph-":"color-")+k+": "+tokens[k]+";").join("\n")+"\n}\n";
}
return Object.freeze({modes,keys,contrast,derive,pairs,check,resolve,cssBlock});
});
