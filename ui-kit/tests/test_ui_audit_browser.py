"""Seeded local audit fixture: actual Chromium rendering."""
import sys, tempfile, unittest
from pathlib import Path
from http.server import SimpleHTTPRequestHandler, ThreadingHTTPServer
from functools import partial
from threading import Thread
ROOT=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(ROOT/"scripts"))
from ui_audit_browser import capture
class AuditBrowserTests(unittest.TestCase):
    def test_seeded_and_valid(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);site=root/"site";site.mkdir()
            valid='<!doctype html><html lang="en"><meta name="viewport" content="width=device-width"><body style="background:white;color:black"><h1>Test</h1><button>Save</button><a href="#end">End</a><p id="end">Readable</p></body></html>'
            bad=valid.replace("<button>Save</button>",'<button></button><div style="width:700px">Wide</div><p style="color:#eeeeee">Low contrast</p><a href="#missing">Missing</a>')
            (site/"valid.html").write_text(valid);(site/"bad.html").write_text(bad)
            server=ThreadingHTTPServer(("127.0.0.1",0),partial(SimpleHTTPRequestHandler,directory=str(site)));t=Thread(target=server.serve_forever,daemon=True);t.start()
            try:
                plan={"schema":1,"revision":"synthetic","cases":[{"id":n,"url":f"http://127.0.0.1:{server.server_port}/{n}.html","width":360,"height":800,"context":"fixture"} for n in ("valid","bad")]}
                result=capture(plan,root/"audit")
                good,bad=result["cases"];self.assertEqual("OBSERVED",good["status"]);self.assertEqual([],good["result"]["issues"])
                self.assertEqual("OBSERVED",bad["status"]);self.assertTrue({"PAGE_OVERFLOW","NAME_CANDIDATE","CONTRAST_CANDIDATE","MISSING_ANCHOR"}<={x["code"] for x in bad["result"]["issues"]})
                self.assertTrue((root/"audit/visual-manifest.json").is_file())
                self.assertTrue((root/"audit/bad.png").is_file())
                with self.assertRaises(FileExistsError): capture(plan,root/"audit")
            finally: server.shutdown();server.server_close();t.join()
if __name__=="__main__":unittest.main()
