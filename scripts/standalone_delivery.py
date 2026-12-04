#!/usr/bin/env python3
"""Build a single-page offline demo from a reviewed static product site."""
import argparse
import base64
import gzip
import hashlib
import html
from html.parser import HTMLParser
import json
import mimetypes
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET
import zipfile

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = {"daisyui": "5.8.3", "tailwindcss": "4.1.18", "@tailwindcss/cli": "4.1.18"}
CSP = ("default-src 'none'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; "
       "img-src data: blob:; font-src data:; media-src data: blob:; connect-src 'none'; "
       "object-src 'none'; frame-src 'none'; base-uri 'none'; form-action 'none'; worker-src 'none'")
URL = re.compile(r"""url\(\s*(?:"([^"]*)"|'([^']*)'|([^)'"]*))\s*\)""", re.I)
NETWORK_JS = re.compile(r"\b(?:fetch|XMLHttpRequest|WebSocket|EventSource|Worker|SharedWorker|importScripts)\s*\(|\bimport\s*\(|\bsendBeacon\s*\(|\bserviceWorker\b")
MEDIA = {".svg": "image/svg+xml", ".png": "image/png", ".jpg": "image/jpeg", ".jpeg": "image/jpeg",
         ".gif": "image/gif", ".webp": "image/webp", ".avif": "image/avif", ".ico": "image/x-icon",
         ".woff": "font/woff", ".woff2": "font/woff2", ".ttf": "font/ttf", ".otf": "font/otf",
         ".mp3": "audio/mpeg", ".mp4": "video/mp4", ".webm": "video/webm"}
def digest(data):
    return hashlib.sha256(data).hexdigest()

def compile_ui(site, ui=ROOT/"ui-kit"):
    """Compile actual pinned dependencies against the target site's source."""
    node = ui/"node_modules"
    lock = json.loads((ui/"package-lock.json").read_text())
    for name, version in VERSIONS.items():
        pkg = json.loads((node/name/"package.json").read_text())
        if pkg.get("version") != version or lock["packages"]["node_modules/"+name]["version"] != version:
            raise ValueError("Unexpected installed/locked version: "+name)
    cli_dir = node/"@tailwindcss/cli"
    cli = json.loads((cli_dir/"package.json").read_text())["bin"]
    cli = cli["tailwindcss"] if isinstance(cli,dict) else cli
    notices = {}
    for name in ("daisyui","tailwindcss"):
        license_file = next((p for p in (node/name).iterdir() if p.name.lower() in ("license","license.md","license.txt")),None)
        if license_file is None:
            raise ValueError("Missing library license: "+name)
        notices[name] = license_file.read_text(encoding="utf-8")
    with tempfile.TemporaryDirectory(prefix=".standalone-",dir=ui) as temp:
        temp = Path(temp)
        source = temp/"input.css"
        # JSON quoting protects the CSS string. Use a scoped scanner, not the skill's demo inventory.
        target = json.dumps(os.path.relpath(site,temp).replace(os.sep,"/"))
        source.write_text('@import "tailwindcss" source(none);\n@source '+target+';\n@plugin "daisyui" { themes: false; }\n',encoding="utf-8")
        out = temp/"compiled.css"
        subprocess.run(["node",str(cli_dir/cli),"-i",str(source),"-o",str(out),"--minify"],cwd=ui,check=True)
        css = out.read_bytes()
    if len(css)<1000 or b"daisyui" not in css.lower():
        raise ValueError("Compiled CSS does not contain daisyUI build marker")
    return css, notices

class Assets:
    def __init__(self,site,compiled_path,compiled,licenses):
        self.site=site.resolve()
        self.compiled_path=compiled_path
        self.compiled=compiled
        self.licenses=licenses
        self.files={}
    def resolve(self,url,parent):
        if "\\" in url or any(ord(c)<32 for c in url):
            raise ValueError("Invalid URL: "+url)
        u=urlsplit(url)
        if u.scheme or u.netloc or u.query or u.fragment or not u.path or u.path.startswith("/"):
            raise ValueError("Only relative local asset paths supported: "+url)
        dest=(self.site/parent/unquote(u.path)).resolve()
        if not dest.is_relative_to(self.site):
            raise ValueError("Asset escapes site: "+url)
        return dest.relative_to(self.site).as_posix()
    def get(self,path):
        if path==self.compiled_path:
            data=self.compiled
        else:
            data=(self.site/path).read_bytes()
        self.files[path]=data
        return data
    def media(self,url,parent):
        if url.startswith("#"):
            return url
        if url.startswith("data:"):
            if not re.match(r"data:(?:image/(?:png|jpeg|gif|webp|avif|svg\+xml|x-icon)|font/(?:woff2?|ttf|otf)|audio/mpeg|video/(?:mp4|webm))[;,]",url,re.I):
                raise ValueError("Unsupported data URI")
            # Existing embedded assets need an explicit source-level approval.
            if not self.licenses.get("@embedded",{}).get("redistribute") or not self.licenses.get("@embedded",{}).get("license"):
                # The compiler's own embedded assets are covered by its library notices;
                # only this exact compiled stylesheet may use that exemption.
                if not getattr(self,"compiler_data",False):
                    raise ValueError("Existing embedded media requires @embedded license approval")
            return url
        path=self.resolve(url,parent)
        mime=MEDIA.get(Path(path).suffix.lower())
        if not mime:
            raise ValueError("Unsupported media: "+path)
        approval=self.licenses.get(path,{})
        if approval.get("redistribute") is not True or not isinstance(approval.get("license"),str) or not approval["license"].strip():
            raise ValueError("Missing explicit redistribution/license record: "+path)
        data=self.get(path)
        if mime=="image/svg+xml":
            root=ET.fromstring(data)
            for el in root.iter():
                tag=el.tag.split("}")[-1].lower() if isinstance(el.tag,str) else ""
                if tag in ("script","foreignobject","style","iframe","image","use","animate","set"):
                    raise ValueError("Unsupported active or nested SVG: "+path)
                for k,v in el.attrib.items():
                    key=k.split("}")[-1].lower()
                    if key.startswith("on") or (key in ("href","src") and not v.startswith("#")) or ("url(" in v.lower() and not re.fullmatch(r"url\(#[-\w:.]+\)",v)):
                        raise ValueError("External/active SVG reference: "+path)
        return "data:"+mime+";base64,"+base64.b64encode(data).decode("ascii")
    def css(self,text,parent,compiler=False):
        if re.search(r"@import\b",text,re.I):
            raise ValueError("CSS @import is unsupported; use ordered stylesheet links")
        if re.search(r"</style",text,re.I):
            raise ValueError("Unsafe CSS closing tag")
        self.compiler_data=compiler
        try:
            def repl(m):
                raw=next(x for x in m.groups() if x is not None).strip()
                if not raw or "\\" in raw:
                    raise ValueError("Unsupported CSS URL syntax")
                return 'url("'+self.media(raw,parent).replace('"',"%22")+'")'
            result=URL.sub(repl,text)
            if re.search(r"\burl\s*\(",URL.sub("",text),re.I):
                raise ValueError("Unsupported/unparsed CSS URL")
            # image-set string URLs are ambiguous; use url(...) instead or omit.
            if re.search(r"(?:-webkit-)?image-set\(\s*['\"]",text,re.I):
                raise ValueError("Unsupported CSS image-set string URL")
            return result
        finally:
            self.compiler_data=False

def tag_string(tag,attrs):
    return "<"+tag+"".join(" "+k if v is None else " "+k+'="'+html.escape(v,quote=True)+'"' for k,v in attrs)+">"

class Bundler(HTMLParser):
    def __init__(self,assets,metadata):
        super().__init__(convert_charrefs=False)
        self.assets=assets
        self.metadata=metadata
        self.parts=[]
        self.deferred=[]
        self.capture=None
        self.buffer=[]
        self.compiled_count=0
        self.heads=0
        self.bodies=0
        self.inline_code=False
    def js(self,text):
        if re.search(r"</script",text,re.I) or NETWORK_JS.search(text):
            raise ValueError("Unsafe script closing tag or unsupported network/worker/module API")
        return text
    def handle_decl(self,decl):
        if decl.lower()!="doctype html":
            raise ValueError("Only HTML5 doctype supported")
        self.parts.append("<!"+decl+">")
    def handle_comment(self,data):
        if self.capture:
            raise ValueError("Unexpected comment in captured element")
        self.parts.append("<!--"+data+"-->")
    def handle_data(self,data):
        (self.buffer if self.capture else self.parts).append(data)
    def handle_entityref(self,name):
        self.handle_data("&"+name+";")
    def handle_charref(self,name):
        self.handle_data("&#"+name+";")
    def handle_startendtag(self,tag,attrs):
        if tag not in ("img","source","br","hr","input","meta","link","col","area","wbr","path","circle","rect","line","polyline","polygon","ellipse","stop","use"):
            raise ValueError("Unsupported self-closing tag: "+tag)
        self.handle_starttag(tag,attrs)
        if tag in ("path","circle","rect","line","polyline","polygon","ellipse","stop","use"):
            self.handle_endtag(tag)
    def handle_starttag(self,tag,attrs):
        d=dict(attrs)
        if len(d)!=len(attrs):
            raise ValueError("Duplicate HTML attributes")
        if tag in ("base","iframe","frame","object","embed","portal","fencedframe","applet"):
            raise ValueError("Unsupported element: "+tag)
        if any(k in d for k in ("srcset","ping","srcdoc","formaction","background","manifest")):
            raise ValueError("Unsupported URL-bearing attribute")
        if tag=="meta" and "http-equiv" in d:
            raise ValueError("Existing http-equiv requires manual review")
        if tag=="html":
            d["data-library"]="daisyui"
        if tag=="head":
            self.heads+=1
            self.parts.append("<head>")
            self.parts.append('<meta http-equiv="Content-Security-Policy" content="'+html.escape(CSP,quote=True)+'">')
            data=json.dumps(self.metadata,ensure_ascii=True).replace("<","\\u003c")
            self.parts.append('<script type="application/json" id="ph-build-metadata">'+data+'</script>')
            return
        if tag=="link":
            if d.get("rel","").lower()=="stylesheet" and "href" in d:
                if set(d)-{"rel","href","media","id","type"}:
                    raise ValueError("Unsupported stylesheet link attributes")
                path=self.assets.resolve(d["href"],".")
                self.compiled_count+=int(path==self.assets.compiled_path)
                raw=self.assets.get(path).decode("utf-8")
                css=self.assets.css(raw,str(Path(path).parent),path==self.assets.compiled_path)
                self.parts.append(tag_string("style",[(k,v) for k,v in d.items() if k in ("media","id")])+css+"</style>")
                return
            if d.get("rel","").lower() in ("icon","shortcut icon") and d.get("href"):
                d["href"]=self.assets.media(d["href"],".")
            else:
                raise ValueError("Unsupported link relation: "+str(d.get("rel")))
        if tag=="script":
            typ=(d.get("type") or "").lower()
            if typ not in ("","text/javascript","application/javascript","application/json","application/ld+json"):
                raise ValueError("Only classic JavaScript and inert JSON scripts supported")
            if any(k in d for k in ("async","nomodule","integrity","crossorigin")):
                raise ValueError("Unsupported script execution attributes")
            self.capture=("script",d);self.buffer=[]
            return
        if tag=="style":
            self.capture=("style",d);self.buffer=[]
            return
        if tag=="form" and d.get("action") not in (None,"","#"):
            raise ValueError("External or multi-page form action")
        for k,v in list(d.items()):
            if v is None: continue
            if k=="style":
                d[k]=self.assets.css(v,".")
            elif k.startswith("on"):
                self.js(v)
            elif k in ("src","poster"):
                if tag not in ("img","audio","video","source","input"):
                    raise ValueError("Unexpected media attribute")
                d[k]=self.assets.media(v,".")
            elif k in ("href","xlink:href") and tag!="link":
                if not v.startswith("#"):
                    raise ValueError("Only same-document links supported: "+v)
            elif k in ("data","cite","longdesc","usemap") and not v.startswith("#"):
                raise ValueError("Unsupported URL-bearing attribute "+k)
            elif "url(" in v.lower() and tag!="link":
                d[k]=self.assets.css(v,".")
        self.parts.append(tag_string(tag,list(d.items())))
    def handle_endtag(self,tag):
        if self.capture:
            kind,d=self.capture
            if tag!=kind: raise ValueError("Unclosed script/style")
            body="".join(self.buffer)
            self.capture=None;self.buffer=[]
            if kind=="style":
                self.parts.append(tag_string("style",list(d.items()))+self.assets.css(body,".")+"</style>")
                return
            typ=(d.get("type") or "").lower()
            if typ in ("application/json","application/ld+json"):
                if "src" in d: raise ValueError("External JSON scripts are unsupported")
                json.loads(body)
                self.parts.append(tag_string("script",list(d.items()))+body+"</script>")
                return
            if "src" in d:
                if body.strip(): raise ValueError("External script also has inline code")
                path=self.assets.resolve(d.pop("src"),".")
                body=self.assets.get(path).decode("utf-8")
                defer="defer" in d
                d.pop("defer",None)
                result=tag_string("script",list(d.items()))+self.js(body)+"</script>"
                (self.deferred if defer else self.parts).append(result)
            else:
                if "defer" in d: raise ValueError("Inline defer is unsupported")
                self.inline_code=True
                self.parts.append(tag_string("script",list(d.items()))+self.js(body)+"</script>")
            return
        if tag=="body":
            self.bodies+=1
            self.parts.extend(self.deferred)
        self.parts.append("</"+tag+">")
    def result(self):
        if self.capture or self.heads!=1 or self.bodies!=1 or self.compiled_count!=1:
            raise ValueError("Require one head, one closed body and one compiled daisyUI link")
        if self.inline_code and self.deferred:
            raise ValueError("Mixed inline executable and deferred scripts need manual ordering review")
        return "".join(self.parts)

def build(site,out,version,licenses,compiled_path="assets/daisyui.css",pages=False,public_synthetic=False,ui=ROOT/"ui-kit"):
    site=Path(site).resolve();out=Path(out).absolute()
    if out.exists() or out.is_symlink() or out.resolve().is_relative_to(site):
        raise ValueError("Output must be a new directory outside source site")
    if pages and not public_synthetic:
        raise ValueError("Pages ZIP requires explicit public-synthetic approval")
    if not version.strip() or len(version)>100:
        raise ValueError("Product version required")
    if not isinstance(licenses,dict): raise ValueError("License manifest must be an object")
    compiled_path=Path(compiled_path).as_posix()
    if Path(compiled_path).is_absolute() or ".." in Path(compiled_path).parts:
        raise ValueError("Invalid compiled CSS path")
    original=(site/"index.html").read_bytes()
    compiled,library_notices=compile_ui(site,ui)
    assets=Assets(site,compiled_path,compiled,licenses)
    metadata={"schema":1,"product_version":version,"libraries":VERSIONS,"compiled_css_sha256":digest(compiled),
              "source_index_sha256":digest(original),"compiled_path":compiled_path,"packager":"ProductHero standalone delivery"}
    parser=Bundler(assets,metadata)
    parser.feed(original.decode("utf-8"));parser.close()
    result=parser.result()
    notices="\n\n".join(name+"\n"+notice for name,notice in library_notices.items())
    notices+="\n\nApproved embedded assets:\n"+json.dumps({k:v for k,v in licenses.items() if k in assets.files or k=="@embedded"},indent=2)
    # Include library and media notices in the single-file artifact itself.
    result=result.replace("</head>","<script type=\"application/json\" id=\"ph-license-notices\">"+json.dumps(notices).replace("<","\\u003c")+"</script></head>",1)
    standalone=result.encode("utf-8")
    report={**metadata,"status":"BUILT_NOT_VERIFIED","standalone_sha256":digest(standalone),
            "standalone_bytes":len(standalone),"gzip_bytes":len(gzip.compress(standalone,mtime=0)),
            "assets":[{"path":p,"sha256":digest(b),"bytes":len(b)} for p,b in sorted(assets.files.items())],
            "pages_package":pages,"verification":"NOT RUN",
            "limitations":"Static subset only; no arbitrary JS security, secret detection, production or universal offline guarantee. Browser parity required."}
    out.mkdir(parents=False,exist_ok=False)
    (out/"standalone.html").write_bytes(standalone)
    # Modular snapshot includes only referenced local assets, not the entire private workspace.
    modular=out/"modular";modular.mkdir()
    (modular/"index.html").write_bytes(original)
    for path,data in assets.files.items():
        target=modular/path;target.parent.mkdir(parents=True,exist_ok=True);target.write_bytes(data)
    (out/"LICENSES.txt").write_text(notices,encoding="utf-8")
    (out/"build-report.json").write_text(json.dumps(report,indent=2)+"\n",encoding="utf-8")
    if pages:
        with zipfile.ZipFile(out/"pages.zip","x",compression=zipfile.ZIP_DEFLATED) as z:
            z.writestr("index.html",standalone);z.writestr(".nojekyll","");z.writestr("LICENSES.txt",notices)
    return report

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument("site",type=Path);p.add_argument("out",type=Path)
    p.add_argument("--version",required=True);p.add_argument("--licenses",type=Path)
    p.add_argument("--compiled-path",default="assets/daisyui.css")
    p.add_argument("--pages",action="store_true");p.add_argument("--confirm-public-synthetic",action="store_true")
    a=p.parse_args()
    try:
        licenses=json.loads(a.licenses.read_text()) if a.licenses else {}
        print(json.dumps(build(a.site,a.out,a.version,licenses,a.compiled_path,a.pages,a.confirm_public_synthetic),indent=2))
    except (OSError,ValueError,KeyError,TypeError,ET.ParseError,subprocess.CalledProcessError) as exc:
        print("BLOCKED:",exc,file=sys.stderr);return 2
    return 0

if __name__=="__main__":
    sys.exit(main())
