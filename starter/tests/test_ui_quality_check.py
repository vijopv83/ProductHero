import sys, unittest
from pathlib import Path
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
from ui_quality_check import scan_file
class UIQualityTests(unittest.TestCase):
    def test_good_fixture_has_no_findings(self):
        self.assertEqual([],scan_file(ROOT/'tests/fixtures/ui-quality/good.html'))
    def test_bad_fixture_flags_key_smells(self):
        rules={x['rule'] for x in scan_file(ROOT/'tests/fixtures/ui-quality/bad.html')}
        for rule in ('A11Y001','SEM001','FORM001','A11Y003','SEC001','COPY001','A11Y004','MOTION002','MOTION001'):
            self.assertIn(rule,rules)
if __name__=='__main__': unittest.main()
