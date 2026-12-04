"use strict";
async function api(path,body){const r=await fetch(path,body===undefined?{}:{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});const d=await r.json();if(!r.ok)throw Error(d.error||"Request failed");return d}
const demo={mock:false,state:()=>api("/api/state"),checkout:body=>api("/api/checkout",body),transition:(id,status)=>api("/api/transition",{id,status})};
