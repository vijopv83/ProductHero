(() => {
"use strict";
const $ = id => document.getElementById(id);
const root = document.documentElement;
const set = (id, text) => { $(id).textContent = text; };
const build = window.PH_BUILD;
if (build?.ready) {
  const link = document.createElement("link");
  link.rel = "stylesheet"; link.href = "assets/daisyui.css";
  link.onload = () => { root.dataset.library = "daisyui"; set("build-status","Local daisyUI " + build.version + " build loaded."); };
  link.onerror = () => set("build-status","Compiled CSS unavailable; original local fallback active.");
  $("foundation").before(link);
}
const validThemes = ["light","mono","dark"];
function theme(value) {
  root.dataset.theme = validThemes.includes(value) ? value : "light";
  $("theme").value = root.dataset.theme;
  try { localStorage.setItem("ph-ui-kit-theme", root.dataset.theme); } catch (_) {}
}
try { theme(localStorage.getItem("ph-ui-kit-theme")); } catch (_) { theme("light"); }
$("theme").addEventListener("change", e => theme(e.target.value));
function filter() {
  const q = $("search").value.trim().toLowerCase();
  let n = 0;
  for (const tr of $("queue").rows) { tr.hidden = !tr.textContent.toLowerCase().includes(q); if (!tr.hidden) n++; }
  $("empty").hidden = n !== 0;
}
$("search").addEventListener("input", filter);
let draft = "";
$("example-form").addEventListener("submit", e => {
  e.preventDefault();
  const data = new FormData(e.currentTarget);
  const reference = String(data.get("reference")).trim(), description = String(data.get("description")).trim();
  if (!reference || !description) { set("form-result","Enter a reference and description."); return; }
  draft = reference + " — " + description;
  set("confirm-details",draft); $("confirm").returnValue = ""; $("confirm").showModal();
});
$("confirm").addEventListener("close", () => set("form-result", $("confirm").returnValue === "confirm" ? "Local draft confirmed: " + draft : "Draft not confirmed."));
let audit = "Draft", incident = "Unreviewed";
function updateAudit() {
  const maker = $("role").value === "maker";
  set("audit-state",audit);
  $("submit-audit").disabled = !maker || !["Draft","Returned"].includes(audit);
  $("approve-audit").disabled = maker || audit !== "Submitted";
  $("return-audit").disabled = maker || audit !== "Submitted";
}
$("role").addEventListener("change", updateAudit);
function transition(action) {
  const maker = $("role").value === "maker";
  if (action === "submit" && maker && ["Draft","Returned"].includes(audit)) audit = "Submitted";
  else if (action === "approve" && !maker && audit === "Submitted") audit = "Approved";
  else if (action === "return" && !maker && audit === "Submitted") {
    if (!$("reason").value.trim()) { set("audit-result","Enter a return reason."); $("reason").focus(); return; }
    audit = "Returned";
  } else { set("audit-result","Action not permitted for current simulated role/state."); return; }
  set("audit-result","Local example state: " + audit); updateAudit();
}
$("submit-audit").addEventListener("click",()=>transition("submit"));
$("approve-audit").addEventListener("click",()=>transition("approve"));
$("return-audit").addEventListener("click",()=>transition("return"));
$("save-atr").addEventListener("click",()=> {
  const value = $("atr").value.trim();
  set("atr-status",value ? "Local action recorded: " + value : "Enter a corrective action.");
});
$("export").addEventListener("click",()=> {
  const csv = "Investor,Called USD,Received USD,Outstanding USD\r\nLP A,10000.00,10000.00,0.00\r\nLP B,20000.00,15000.00,5000.00\r\n";
  const url = URL.createObjectURL(new Blob([csv],{type:"text/csv;charset=utf-8"}));
  const a = document.createElement("a"); a.href=url; a.download="illustrative-reconciliation.csv"; a.click(); setTimeout(()=>URL.revokeObjectURL(url),1000);
});
function review(next) {
  if (incident !== "Unreviewed") return;
  if (!$("event-note").value.trim()) { set("event-result","Enter a review note."); $("event-note").focus(); return; }
  incident=next; set("event-state",incident); set("event-result","Synthetic review recorded: " + incident);
  $("ack").disabled=true; $("dismiss").disabled=true;
}
$("ack").addEventListener("click",()=>review("Acknowledged"));
$("dismiss").addEventListener("click",()=>review("False positive"));
$("reset").addEventListener("click",()=> {
  $("example-form").reset(); draft=""; $("search").value=""; filter();
  $("role").value="maker"; audit="Draft"; updateAudit();
  incident="Unreviewed"; set("event-state",incident); $("ack").disabled=false; $("dismiss").disabled=false;
  for (const id of ["reason","atr","event-note"]) $(id).value="";
  for (const id of ["form-result","audit-result","atr-status","event-result"]) set(id,"");
});
updateAudit();
})();
