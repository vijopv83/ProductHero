import csv
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "commercial" / "scripts" / "prioritize_backlog.py"


class PrioritizeTests(unittest.TestCase):
    def test_mandatory_control_protected_and_discretionary_ranked(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "in.csv"
            output = Path(td) / "out.csv"
            source.write_text(
                "feature_id,feature_name,mandatory_gate,reach_per_period,impact,confidence,effort_person_weeks\n"
                "A,Control,yes,0,0,1,1\n"
                "B,Large reach,no,100,2,0.8,2\n"
                "C,Small reach,no,10,1,0.5,2\n",
                encoding="utf-8",
            )
            subprocess.run([sys.executable, str(SCRIPT), str(source), "--output", str(output)], check=True, capture_output=True, text=True)
            with output.open(newline="", encoding="utf-8") as f:
                rows = {row["feature_id"]: row for row in csv.DictReader(f)}
            self.assertEqual(rows["A"]["calculated_priority"], "MANDATORY — protected")
            self.assertEqual(rows["B"]["calculated_rank"], "1")
            self.assertEqual(rows["C"]["calculated_rank"], "2")

    def test_unknown_mandatory_status_is_not_ranked(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "in.csv"
            output = Path(td) / "out.csv"
            source.write_text(
                "feature_id,feature_name,mandatory_gate,reach_per_period,impact,confidence,effort_person_weeks\n"
                "A,Unclassified control,,100,2,0.8,2\n",
                encoding="utf-8",
            )
            subprocess.run([sys.executable, str(SCRIPT), str(source), "--output", str(output)], check=True, capture_output=True, text=True)
            with output.open(newline="", encoding="utf-8") as f:
                row = next(csv.DictReader(f))
            self.assertEqual(row["calculated_priority"], "NEEDS MANDATORY STATUS")
            self.assertEqual(row["calculated_rank"], "")


if __name__ == "__main__":
    unittest.main()
