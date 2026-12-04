import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
SCAN = ROOT / "scripts/design_scan.py"
HTML = '<!doctype html><html lang="en"><head><meta name="viewport" content="width=device-width"></head><body><form><label for="a">Amount</label><input id="a" name="amount"><button type="button" data-testid="save">Save</button></form></body></html>'

class NativeDesignScanTests(unittest.TestCase):
    def run_scan(self, *args):
        return subprocess.run([sys.executable, str(SCAN), *map(str, args), "--json"],
                              capture_output=True, text=True)

    def test_missing_and_empty_target_fail(self):
        with tempfile.TemporaryDirectory() as d:
            self.assertEqual(2, self.run_scan(Path(d) / "missing").returncode)
            self.assertEqual(2, self.run_scan(d).returncode)

    def test_contract_removal_and_addition(self):
        with tempfile.TemporaryDirectory() as d:
            site = Path(d) / "site"
            site.mkdir()
            page = site / "index.html"
            base = Path(d) / "before.json"
            page.write_text(HTML, encoding="utf-8")
            self.assertEqual(0, self.run_scan(site, "--snapshot", base).returncode)
            self.assertEqual(2, self.run_scan(site, "--snapshot", base).returncode)
            page.write_text(HTML.replace("</form>", '<button type="button">Help</button></form>'), encoding="utf-8")
            result = self.run_scan(site, "--baseline", base)
            self.assertEqual(0, result.returncode, result.stderr)
            self.assertEqual([], json.loads(result.stdout)["removed_contracts"])
            page.write_text(HTML.replace('data-testid="save"', ""), encoding="utf-8")
            result = self.run_scan(site, "--baseline", base)
            self.assertEqual(1, result.returncode, result.stderr)
            self.assertTrue(json.loads(result.stdout)["removed_contracts"])

    def test_static_not_browser_pass(self):
        with tempfile.TemporaryDirectory() as d:
            page = Path(d) / "index.html"
            page.write_text(HTML, encoding="utf-8")
            r = self.run_scan(page)
            self.assertEqual(0, r.returncode)
            self.assertEqual("NOT RUN", json.loads(r.stdout)["browser"])

    def test_invalid_baseline(self):
        with tempfile.TemporaryDirectory() as d:
            page = Path(d) / "index.html"
            page.write_text(HTML, encoding="utf-8")
            base = Path(d) / "bad.json"
            base.write_text("{}", encoding="utf-8")
            self.assertEqual(2, self.run_scan(page, "--baseline", base).returncode)
