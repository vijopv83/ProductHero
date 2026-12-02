import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPT = ROOT / "commercial" / "scripts" / "scenario_analysis.py"
SPEC = importlib.util.spec_from_file_location("scenario_analysis", SCRIPT)
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class ScenarioTests(unittest.TestCase):
    def test_low_base_high_unit_economics(self):
        data = {
            "model": "unit-economics",
            "scenarios": {
                name: {
                    "monthly_revenue_per_customer": revenue,
                    "monthly_variable_cost_per_customer": 100,
                    "monthly_fixed_cost": 1000,
                    "customer_acquisition_cost": 500,
                    "monthly_logo_churn_rate": 0.05,
                }
                for name, revenue in [("low", 200), ("base", 400), ("high", 600)]
            },
        }
        result = MODULE.run(data)
        self.assertEqual(list(result["scenarios"]), ["low", "base", "high"])
        self.assertEqual(result["scenarios"]["low"]["monthly_contribution_per_customer"], 100)
        self.assertEqual(result["scenarios"]["high"]["monthly_contribution_per_customer"], 500)

    def test_missing_scenario_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.run({"model": "unit-economics", "scenarios": {"base": {}}})

    def test_invalid_model_rejected(self):
        with self.assertRaises(ValueError):
            MODULE.run({"model": "forecast", "scenarios": {"base": {}}})


if __name__ == "__main__":
    unittest.main()
