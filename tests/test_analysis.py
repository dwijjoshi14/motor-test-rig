import copy
import csv
import tempfile
import unittest
from pathlib import Path

from motor_test.analysis import analyse_capture
from motor_test.backends import SimulationBackend
from motor_test.report import write_outputs


class StepAnalysisTests(unittest.TestCase):
    def setUp(self) -> None:
        self.backend = SimulationBackend(seed=7)
        self.capture = self.backend.capture()

    def test_simulation_capture_passes(self) -> None:
        result = analyse_capture(self.capture)
        self.assertEqual(result["verdict"], "PASS")
        self.assertTrue(self.backend.simulated)
        self.assertEqual(len(result["steps"]), 6)
        self.assertAlmostEqual(result["summary"]["mean_kt_nm_per_a"], 0.040, delta=0.002)
        self.assertGreater(result["summary"]["peak_efficiency_pct"], 60.0)
        self.assertTrue(all(check["ok"] for check in result["checks"]))

    def test_hot_step_fails_temperature(self) -> None:
        hot = copy.deepcopy(self.capture)
        for row in hot:
            row["temp_c"] = round(row["temp_c"] + 50.0, 3)
        result = analyse_capture(hot)
        self.assertEqual(result["verdict"], "FAIL")
        check = next(c for c in result["checks"] if c["name"] == "temperature")
        self.assertFalse(check["ok"])

    def test_bad_current_fails_efficiency(self) -> None:
        lossy = copy.deepcopy(self.capture)
        for row in lossy:
            row["current_a"] = round(row["current_a"] * 2.2, 3)
        result = analyse_capture(lossy)
        self.assertEqual(result["verdict"], "FAIL")
        check = next(c for c in result["checks"] if c["name"] == "efficiency")
        self.assertFalse(check["ok"])

    def test_outputs_are_written(self) -> None:
        result = analyse_capture(self.capture)
        with tempfile.TemporaryDirectory() as tmp:
            paths = write_outputs(Path(tmp), self.capture, result, self.backend)
            report = paths["report"].read_text(encoding="utf-8")
            self.assertIn("FINAL VERDICT: PASS", report)
            self.assertIn("simulated", report.lower())
            with paths["samples"].open(newline="", encoding="utf-8") as f:
                rows = list(csv.DictReader(f))
            self.assertEqual(len(rows), len(self.capture))
            with paths["steps"].open(newline="", encoding="utf-8") as f:
                steps = list(csv.DictReader(f))
            self.assertEqual(len(steps), 6)
            self.assertTrue(paths["json"].exists())


if __name__ == "__main__":
    unittest.main()
