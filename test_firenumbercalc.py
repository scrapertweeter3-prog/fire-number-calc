"""CLI regression tests for the extra years reported when spending grows."""

import json
from pathlib import Path
import subprocess
import sys
import unittest


class BudgetTimelineTest(unittest.TestCase):
    def report(self, saving, growth, *flags):
        result = subprocess.run(
            [sys.executable, str(Path(__file__).with_name("firenumbercalc.py")),
             "--spending", "40000", "--rate", "0.04", "--balance", "100000",
             "--saving", str(saving), "--growth", str(growth), *flags],
            capture_output=True, text=True, check=True,
        )
        return result.stdout

    def test_neither_target_is_reached(self):
        report = json.loads(self.report(10, 0.02, "--json"))
        self.assertEqual(report["years_flat_budget"], "never")
        self.assertEqual(report["years_growing_budget"], "never")
        self.assertEqual(report["extra_years_from_growing_budget"], "never")
        self.assertRegex(self.report(10, 0.02), r"Extra working years\s+never\s*$")

    def test_reachable_targets_keep_the_numeric_difference(self):
        report = json.loads(self.report(100000, 0.02, "--json"))
        self.assertEqual(report["years_flat_budget"], "9")
        self.assertEqual(report["years_growing_budget"], "12")
        self.assertEqual(report["extra_years_from_growing_budget"], "3")
