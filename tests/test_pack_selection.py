import importlib.util
from pathlib import Path
import unittest

SPEC = importlib.util.spec_from_file_location("select_packs", Path(__file__).resolve().parents[1]/"scripts/select_packs.py")
mod = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(mod)

class PackSelectionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packs = mod.load_catalog()
    def test_initial_inventory(self):
        for kind, minimum in {"domain":28,"bfsi":12,"business":16,"fund":20}.items():
            self.assertGreaterEqual(sum(p["kind"]==kind for p in self.packs.values()),minimum)
    def test_parent_and_deduplication(self):
        r = mod.resolve_selection(self.packs,"DOM-04",["DOM-01","DOM-01"],["BFSI-03","BFSI-03"],["BIZ-07"])
        self.assertEqual(["DOM-04","DOM-01","BFSI-03","BIZ-07"],r["selected_ids"])
        self.assertEqual(len(set(r["existing_ui_components"])),len(r["existing_ui_components"]))
    def test_implicit_bfsi_parent(self):
        r = mod.resolve_selection(self.packs,"DOM-04",bfsi=["BFSI-11"])
        self.assertEqual(["DOM-04","DOM-01","BFSI-11"],r["selected_ids"])
    def test_no_unrelated_packs(self):
        r = mod.resolve_selection(self.packs,"DOM-08",business=["BIZ-13"])
        self.assertEqual(["DOM-08","BIZ-13"],r["selected_ids"])
        self.assertEqual(2,len(r["references"]))
    def test_fund_parent(self):
        r = mod.resolve_selection(self.packs,"DOM-02",fund=["FA-06","FA-06"])
        self.assertEqual(["DOM-02","DOM-16","FA-06"],r["selected_ids"])
    def test_new_industry_packs_select_independently(self):
        for number in range(17, 29):
            key = f"DOM-{number:02}"
            with self.subTest(key=key):
                r = mod.resolve_selection(self.packs,key,business=["BIZ-16"])
                self.assertEqual([key,"BIZ-16"],r["selected_ids"])
                self.assertEqual(2,len(r["references"]))
    def test_invalid_id(self):
        with self.assertRaises(ValueError):
            mod.resolve_selection(self.packs,"DOM-999")
    def test_wrong_kind(self):
        with self.assertRaises(ValueError):
            mod.resolve_selection(self.packs,"BIZ-07")
        with self.assertRaises(ValueError):
            mod.resolve_selection(self.packs,"DOM-01",business=["BFSI-01"])

if __name__=="__main__":
    unittest.main()
