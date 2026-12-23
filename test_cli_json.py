"""CLI JSON regression tests for growing-budget fields."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


class JsonGrowingBudgetTest(unittest.TestCase):
    def run_json(self, *flags):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("firenumbercalc.py")),
             "--json", "--spending", "40000", "--rate", "0.04",
             "--balance", "100000", "--saving", "24000", *flags],
            capture_output=True, text=True, check=True,
        )
        return json.loads(result.stdout)

    def test_default_growth_omits_growing_budget_fields(self):
        report = self.run_json()
        self.assertEqual(report, {
            "fire_number": 1000000.0,
            "gap": 900000.0,
            "years_flat_budget": "38",
        })

    def test_positive_growth_includes_growing_budget_fields(self):
        report = self.run_json("--growth", "0.02")
        self.assertEqual(list(report), [
            "fire_number",
            "gap",
            "years_flat_budget",
            "years_growing_budget",
            "extra_years_from_growing_budget",
        ])


if __name__ == "__main__":
    unittest.main()
