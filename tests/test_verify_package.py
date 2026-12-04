import importlib.util
from pathlib import Path
import sys
import unittest
from unittest.mock import patch
from subprocess import TimeoutExpired

SPEC=importlib.util.spec_from_file_location("verify_package",Path(__file__).resolve().parents[1]/"scripts/verify_package.py")
mod=importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class RunnerTests(unittest.TestCase):
    def test_pass_and_failure(self):
        r=mod.Runner()
        self.assertTrue(r.run("positive",[sys.executable,"-c","print('ok')"]))
        self.assertFalse(r.run("negative",[sys.executable,"-c","raise SystemExit(3)"]))
        self.assertEqual(["PASSED","FAILED"],[x["status"] for x in r.results])
        self.assertEqual(3,r.results[-1]["returncode"])
    def test_missing_tool_blocked(self):
        r=mod.Runner()
        with patch.object(mod.subprocess,"run",side_effect=FileNotFoundError("missing")):
            self.assertFalse(r.run("missing",["tool"]))
        self.assertEqual("BLOCKED",r.results[-1]["status"])
    def test_timeout_blocked(self):
        r=mod.Runner()
        with patch.object(mod.subprocess,"run",side_effect=TimeoutExpired("tool",1)):
            self.assertFalse(r.run("timeout",["tool"]))
        self.assertEqual("BLOCKED",r.results[-1]["status"])

if __name__=="__main__":
    unittest.main()
