"""Strict packaging tests; actual compiler and browser covered separately."""
import json
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/"scripts"))
from standalone_delivery import Assets,Bundler,build

class TestStandalone(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.site=Path(self.tmp.name)/"site";self.site.mkdir()
        self.assets=Assets(self.site,"daisy.css",b".btn{color:red}",{})
    def parse(self,body,head=""):
        p=Bundler(self.assets,{})
        p.feed('<!doctype html><html><head><link rel="stylesheet" href="daisy.css">'+head+'</head><body>'+body+'</body></html>')
        p.close();return p.result()
    def test_remote_and_unsupported(self):
        for body in ['<img src="https://example.org/x.png">','<iframe src="local.html"></iframe>','<a href="other.html">Other</a>','<script>fetch("/api")</script>','<img srcset="x.png 1x">','<script type="module">x()</script>','<form action="/submit"></form>','<img src="../secret.png">','<style>@import "x.css";</style>']:
            with self.subTest(body=body),self.assertRaises(ValueError):self.parse(body)
    def test_licensed_assets(self):
        (self.site/"logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"><rect width="1" height="1"/></svg>')
        with self.assertRaises(ValueError):self.parse('<img src="logo.svg">')
        self.assets.licenses={"logo.svg":{"license":"original","redistribute":True}}
        self.assertIn("data:image/svg+xml;base64,",self.parse('<img src="logo.svg">'))
        (self.site/"logo.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg"><script>alert(1)</script></svg>')
        with self.assertRaises(ValueError):self.parse('<img src="logo.svg">')
    def test_defer_and_json(self):
        (self.site/"app.js").write_text('document.querySelector("#target").textContent="ok";')
        out=self.parse('<p id="target"></p><script type="application/json" id="mock">{"n":1}</script>','<script defer src="app.js"></script>')
        self.assertLess(out.index('id="target"'),out.index('document.querySelector'))
        self.assertIn('{"n":1}',out)
    def test_compiler_svg_nested_url(self):
        # daisyUI's actual noise texture contains an internal SVG url(%23a).
        css=':root{--fx-noise:url("data:image/svg+xml,%3Crect filter=\'url(%23a)\'/%3E")}'
        self.assertIn("url(%23a)",self.assets.css(css,".",compiler=True))
        with self.assertRaises(ValueError):self.assets.css('div{background:url ("remote.png")}',".")
    def test_css_relative_font(self):
        (self.site/"font.woff2").write_bytes(b"synthetic placeholder bytes, not a valid font")
        self.assets.licenses={"font.woff2":{"license":"unit fixture","redistribute":True}}
        self.assertIn("data:font/woff2;base64,",self.parse('<style>@font-face{src:url(font.woff2)}</style>'))
    def test_no_overwrite_or_unauthorized_pages(self):
        with self.assertRaises(ValueError):build(self.site,self.site,"x",{})
        with self.assertRaises(ValueError):build(self.site,self.site.parent/"out","x",{},pages=True)
    def test_report_is_not_acceptance(self):
        (self.site/"index.html").write_text('<!doctype html><html><head><link rel="stylesheet" href="daisy.css"></head><body><p>Test</p></body></html>')
        out=self.site.parent/"out"
        with patch("standalone_delivery.compile_ui",return_value=(b".btn{color:red}",{"fixture":"synthetic"})):
            report=build(self.site,out,"x",{},compiled_path="daisy.css")
        self.assertEqual("BUILT_NOT_VERIFIED",report["status"])
        self.assertEqual("NOT RUN",json.loads((out/"build-report.json").read_text())["verification"])
        self.assertTrue((out/"modular/daisy.css").is_file())

if __name__=="__main__":unittest.main()
