(()=>{"use strict";const E=PHEnterprise,$=id=>document.getElementById(id),root=document.documentElement;
if(window.PH_BUILD?.ready){const link=document.createElement("link");link.rel="stylesheet";link.href="assets/daisyui.css";link.onload=()=>{root.dataset.library="daisyui";$("lab-library").textContent="Local compiled daisyUI · synthetic records only";};$("foundation").before(link);}
$("theme").addEventListener("change",()=>{root.dataset.theme=$("theme").value;});
E.bindShell($("nav-toggle"),$("lab-nav"),$("crumb"),$("lab-nav").querySelectorAll("a"));
const rows=Array.from({length:12},(_,i)=>({id:"REQ-"+String(i+1).padStart(3,"0"),name:"Synthetic record "+(i+1),state:["Draft","Submitted","Approved"][i%3],amount:(i+1)*100}));
E.mountGrid($("grid"),{label:"requests",columns:[{key:"id",label:"Reference"},{key:"name",label:"Request"},{key:"state",label:"Status"},{key:"amount",label:"Amount",numeric:true}],rows,filterKey:"state",pageSize:4,onBulk:rows=>{$("bulk-result").textContent="Selected: "+rows.map(r=>r.id).join(", ");}});
const form=E.mountForm($("form"),{schema:[{key:"reference",label:"Reference",type:"text",required:true},{key:"decision",label:"Decision",type:"select",options:["Approve","Return"],required:true},{key:"reason",label:"Return reason",type:"textarea",required:true,when:{field:"decision",equals:"Return"}}],onSubmit:v=>{$("form-output").textContent=JSON.stringify(v,null,2);}});
$("reset-form").addEventListener("click",()=>{form.reset();$("form-output").textContent="No submission";});
E.mountChoice($("choice"),{label:"Branch",options:[{value:"B01",label:"Central"},{value:"B02",label:"North"},{value:"B03",label:"South"}],onChange:v=>{$("choice-result").textContent=v?"Selected branch: "+v:"No selection";}});
E.mountForm($("finance"),{schema:[{key:"amount",label:"Amount (USD)",type:"decimal",scale:2,min:"0",required:true},{key:"percentage",label:"Percentage",type:"decimal",scale:2,min:"0",max:"100",required:true}],onSubmit:v=>{$("finance-output").textContent="Amount minor units: "+v.amount+"\nPercentage basis points: "+v.percentage;}});
})();
