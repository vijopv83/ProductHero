import csv
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
SCRIPTS = ROOT / "commercial" / "scripts"


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


commercial = load_module("commercial_model", SCRIPTS / "commercial_model.py")
viability = load_module("viability_assessment", SCRIPTS / "viability_assessment.py")


class CommercialModelTests(unittest.TestCase):
    def test_unit_economics(self):
        result = commercial.unit_economics({
            "monthly_revenue_per_customer": 1000,
            "monthly_variable_cost_per_customer": 250,
            "monthly_fixed_cost": 7500,
            "customer_acquisition_cost": 1500,
            "monthly_logo_churn_rate": 0.05,
        })
        self.assertEqual(result["monthly_contribution_per_customer"], 750)
        self.assertEqual(result["gross_margin_pct"], 75.0)
        self.assertEqual(result["break_even_customers"], 10)
        self.assertEqual(result["cac_payback_months"], 2.0)
        self.assertEqual(result["simple_contribution_ltv"], 15000)
        self.assertEqual(result["simple_ltv_to_cac"], 10.0)

    def test_unit_economics_non_positive_contribution(self):
        result = commercial.unit_economics({
            "monthly_revenue_per_customer": 100,
            "monthly_variable_cost_per_customer": 150,
            "monthly_fixed_cost": 1000,
            "customer_acquisition_cost": 500,
            "monthly_logo_churn_rate": 0.1,
        })
        self.assertIsNone(result["break_even_customers"])
        self.assertIsNone(result["cac_payback_months"])

    def test_invalid_churn_rejected(self):
        with self.assertRaises(ValueError):
            commercial.unit_economics({
                "monthly_revenue_per_customer": 100,
                "monthly_variable_cost_per_customer": 10,
                "monthly_fixed_cost": 100,
                "customer_acquisition_cost": 50,
                "monthly_logo_churn_rate": 1,
            })

    def test_customer_roi(self):
        result = commercial.customer_roi({
            "implementation_cost": 1000,
            "annual_recurring_cost": 200,
            "annual_cash_savings": 1500,
            "annual_incremental_contribution_profit": 0,
            "annual_expected_loss_reduction": 0,
            "annual_monetized_capacity_value": 0,
        })
        self.assertEqual(result["year_one_net_benefit"], 300)
        self.assertEqual(result["year_one_roi_pct"], 25.0)
        self.assertAlmostEqual(result["simple_payback_months"], 9.23, places=2)

    def test_viability_unknown_gate_blocks_proceed(self):
        data = {
            "ratings": {
                key: {"score": 4, "evidence_ids": ["E1"]}
                for key in viability.WEIGHTS
            },
            "critical_gates": {key: "pass" for key in viability.GATES},
        }
        data["critical_gates"]["buyer_access"] = "unknown"
        result = viability.assess(data)
        self.assertEqual(result["recommendation"], "VALIDATION_REQUIRED")
        self.assertEqual(result["evidence_coverage_pct"], 100)

    def test_viability_failed_gate_overrides_high_score(self):
        data = {
            "ratings": {
                key: {"score": 5, "evidence_ids": ["E1"]}
                for key in viability.WEIGHTS
            },
            "critical_gates": {key: "pass" for key in viability.GATES},
        }
        data["critical_gates"]["regulatory_path"] = "fail"
        result = viability.assess(data)
        self.assertEqual(result["recommendation"], "STOP_OR_REDESIGN")

    def test_viability_missing_evidence_is_invalid(self):
        data = {
            "ratings": {"problem_severity": {"score": 5, "evidence_ids": []}},
            "critical_gates": {key: "pass" for key in viability.GATES},
        }
        result = viability.assess(data)
        self.assertEqual(result["recommendation"], "INVALID_ASSESSMENT")

    def test_evidence_register_cross_check(self):
        data = {
            "ratings": {"problem_severity": {"score": 5, "evidence_ids": ["E404"]}},
            "critical_gates": {key: "pass" for key in viability.GATES},
        }
        result = viability.assess(data, evidence_ids={"E1"})
        self.assertEqual(result["recommendation"], "INVALID_ASSESSMENT")


if __name__ == "__main__":
    unittest.main()
