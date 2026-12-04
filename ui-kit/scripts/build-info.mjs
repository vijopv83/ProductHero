import { readFileSync, writeFileSync, existsSync } from "node:fs";
import { createHash } from "node:crypto";
const info = new URL("../site/assets/build-info.js", import.meta.url);
const output = new URL("../site/assets/daisyui.css", import.meta.url);
let record = { ready: false, version: "5.8.3" };
if (!process.argv.includes("--pending")) {
  const pkg = JSON.parse(readFileSync(new URL("../node_modules/daisyui/package.json", import.meta.url), "utf8"));
  if (pkg.version !== record.version || !existsSync(output)) throw Error("Wrong daisyUI version or missing CSS");
  const css = readFileSync(output);
  if (css.length < 1000 || !css.toString().includes(".btn")) throw Error("CSS missing expected component");
  const manifest = JSON.parse(readFileSync(new URL("../build-inputs.json",import.meta.url),"utf8"));
  const paths = manifest.files;
  if(manifest.schema!==1||!Array.isArray(paths)||!paths.length||new Set(paths).size!==paths.length||paths.some(p=>typeof p!=="string"||p.startsWith("/")||p.split("/").includes("..")||p.includes("\\"))) throw Error("Invalid build inputs");
  const lock = JSON.parse(readFileSync(new URL("../package-lock.json",import.meta.url),"utf8"));
  if(lock.packages?.["node_modules/daisyui"]?.version!==record.version) throw Error("Lockfile does not match daisyUI version");
  const sources = createHash("sha256");
  for(const name of paths){sources.update(name+"\0");sources.update(readFileSync(new URL("../../"+name,import.meta.url)));sources.update("\0");}
  record = { ...record, ready: true, bytes: css.length, sha256: createHash("sha256").update(css).digest("hex"), source_sha256: sources.digest("hex") };
}
writeFileSync(info, "window.PH_BUILD = " + JSON.stringify(record) + ";\n");
console.log(record);
