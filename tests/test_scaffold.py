"""Safe scaffold tests with a temporary fixture kit and destination."""
from pathlib import Path
import hashlib
import json
import importlib.util
import tempfile
import unittest

SPEC=importlib.util.spec_from_file_location("scaffold",Path(__file__).resolve().parents[1]/"scripts/scaffold.py")
mod=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class ScaffoldTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)/"kit"
        for path in ["ui-kit/site/assets","prototype-runtime/template/site/assets","prototype-runtime/lib"]:
            (self.root/path).mkdir(parents=True)
        (self.root/"ui-kit/site/assets/build-info.js").write_text('window.PH_BUILD = {"ready":false,"version":"5.8.3"};')
        (self.root/"ui-kit/site/assets/foundation.css").write_text("/* fixture */")
        (self.root/"ui-kit/site/assets/palettes.css").write_text("/* fixture palette */")
        (self.root/"prototype-runtime/template/site/index.html").write_text("<html>fixture</html>")
        for n in ["core.js","components.js","runtime.css"]:
            (self.root/"prototype-runtime/lib"/n).write_text("fixture")
        self.dest=Path(self.tmp.name)/"product"
    def test_default_refuses_uncompiled(self):
        with self.assertRaises(ValueError):
            mod.scaffold(self.dest,root=self.root)
        self.assertFalse(self.dest.exists())
    def test_fallback_creates_new(self):
        path=mod.scaffold(self.dest,True,self.root)
        self.assertTrue(path.is_file())
        self.assertTrue((self.dest/"site/assets/core.js").is_file())
        self.assertIn("not daisyUI",(self.dest/"README.md").read_text())
    def test_compiled_source_provenance_and_stale_rejection(self):
        paths=["ui-kit/build-inputs.json","prototype-runtime/template/site/index.html"]
        manifest=self.root/"ui-kit/build-inputs.json"
        manifest.write_text(json.dumps({"schema":1,"files":paths}))
        css=self.root/"ui-kit/site/assets/daisyui.css"
        css.write_text("/* synthetic compiled asset */")
        h=hashlib.sha256()
        for name in paths:
            h.update(name.encode()+b"\0")
            h.update((self.root/name).read_bytes())
            h.update(b"\0")
        marker={"ready":True,"version":"5.8.3","sha256":hashlib.sha256(css.read_bytes()).hexdigest(),"source_sha256":h.hexdigest()}
        (css.parent/"build-info.js").write_text("window.PH_BUILD = "+json.dumps(marker)+";")
        self.assertEqual(css,mod.compiled_asset(self.root))
        (self.root/paths[1]).write_text("<html>changed</html>")
        with self.assertRaisesRegex(ValueError,"stale"):
            mod.scaffold(self.dest,True,self.root)
        self.assertFalse(self.dest.exists())
    def test_existing_not_overwritten(self):
        self.dest.mkdir()
        marker=self.dest/"keep.txt";marker.write_text("keep")
        with self.assertRaises(ValueError):
            mod.scaffold(self.dest,True,self.root)
        self.assertEqual("keep",marker.read_text())
    def test_rejects_inside_skill(self):
        with self.assertRaises(ValueError):
            mod.scaffold(self.root/"product",True,self.root)

if __name__=="__main__":
    unittest.main()
