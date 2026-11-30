"""Unit tests for Protocol 2.0 academic extension (E3, E4a, E5)."""
import unittest
from pathlib import Path

import numpy as np

from har_project.academic_v2 import (
    expected_calibration_error,
    mcnemar_test,
    run_all,
    select_grid_winner,
    wilcoxon_subject_test,
)


class AcademicV2Tests(unittest.TestCase):
    def test_select_grid_winner_prefers_higher_f1_and_breaks_ties_by_lower_complexity(self):
        records = [
            {"config_label": "complex", "val_macro_f1": 0.95004, "complexity": 50.0},
            {"config_label": "simple", "val_macro_f1": 0.95001, "complexity": 1.0},
            {"config_label": "worse", "val_macro_f1": 0.94000, "complexity": 0.1},
        ]
        winner = select_grid_winner(records)
        self.assertEqual(winner["config_label"], "simple")

    def test_mcnemar_test_handles_exact_and_chi2_regimes(self):
        y = np.array([0, 1, 2, 3, 4, 5])
        same = mcnemar_test(y, y, y)
        self.assertEqual(same["method"], "exact_zero_discordant")
        self.assertEqual(same["p_value"], 1.0)

        # Small discordant regime (<25)
        y_small = np.zeros(20, dtype=int)
        pred_a = np.zeros(20, dtype=int)
        pred_b = np.array([1] * 10 + [0] * 10)
        res_small = mcnemar_test(y_small, pred_a, pred_b)
        self.assertEqual(res_small["method"], "exact_binomial")
        self.assertEqual(res_small["b_a_right_b_wrong"], 10)
        self.assertEqual(res_small["c_a_wrong_b_right"], 0)
        self.assertLess(res_small["p_value"], 0.01)

        # Large discordant regime (>=25)
        y_large = np.zeros(100, dtype=int)
        pred_a2 = np.zeros(100, dtype=int)
        pred_b2 = np.array([1] * 30 + [0] * 70)
        res_large = mcnemar_test(y_large, pred_a2, pred_b2)
        self.assertEqual(res_large["method"], "chi2_continuity_corrected")
        self.assertLess(res_large["p_value"], 1e-6)

    def test_wilcoxon_subject_test_handles_equal_and_shifted_subjects(self):
        a = np.array([0.90, 0.91, 0.92, 0.93, 0.94, 0.95, 0.96, 0.97, 0.98])
        eq = wilcoxon_subject_test(a, a)
        self.assertEqual(eq["p_value"], 1.0)

        b = a - 0.05
        res = wilcoxon_subject_test(a, b)
        self.assertEqual(res["n_subjects"], 9)
        self.assertAlmostEqual(res["mean_diff"], 0.05, places=6)
        self.assertLess(res["p_value"], 0.01)

    def test_expected_calibration_error_distinguishes_perfect_vs_overconfident(self):
        y = np.array([0, 1, 2, 3])
        perfect_probs = np.eye(4)
        ece_perfect, _ = expected_calibration_error(y, perfect_probs, n_bins=10)
        self.assertAlmostEqual(ece_perfect, 0.0, places=10)

        # Predict wrong class with 0.95 confidence -> ECE should be 0.95
        wrong_probs = np.full((4, 4), 0.05 / 3)
        for i in range(4):
            wrong_probs[i, (i + 1) % 4] = 0.95
        ece_wrong, _ = expected_calibration_error(y, wrong_probs, n_bins=10)
        self.assertAlmostEqual(ece_wrong, 0.95, places=6)

    def test_run_all_refuses_to_write_inside_locked_results_directory(self):
        with self.assertRaises(ValueError):
            run_all(results_root="results", output_root="results")
        with self.assertRaises(ValueError):
            run_all(results_root="results", output_root=str(Path("results") / "sub"))


if __name__ == "__main__":
    unittest.main()
