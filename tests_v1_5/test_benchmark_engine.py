import unittest
from v1_5 import BenchmarkCase, run_benchmark, run_benchmark_suite
from v1_5.reference_models import (
    ideal_gas_pressure_pa, hydrostatic_pressure_pa, sensible_heat_j,
    darcy_laminar_pressure_drop_pa, lumped_temperature_analytical_k
)

class TestBenchmarkEngine(unittest.TestCase):
    def test_exact_match_passes(self):
        r = run_benchmark(BenchmarkCase("B1", "exact", 10.0, 10.0))
        self.assertTrue(r.passed)
        self.assertEqual(r.absolute_error, 0.0)

    def test_within_tolerance_passes(self):
        r = run_benchmark(BenchmarkCase("B2", "within", 10.000001, 10.0,
                                        absolute_tolerance=2e-6, relative_tolerance=0))
        self.assertTrue(r.passed)

    def test_outside_tolerance_fails(self):
        r = run_benchmark(BenchmarkCase("B3", "outside", 10.1, 10.0,
                                        absolute_tolerance=1e-4, relative_tolerance=1e-5))
        self.assertFalse(r.passed)

    def test_zero_reference_handled(self):
        r = run_benchmark(BenchmarkCase("B4", "zero", 0.0, 0.0))
        self.assertTrue(r.passed)
        self.assertEqual(r.relative_error, 0.0)

    def test_invalid_nan_rejected(self):
        with self.assertRaises(ValueError):
            run_benchmark(BenchmarkCase("B5", "nan", float("nan"), 1.0))

    def test_negative_tolerance_rejected(self):
        with self.assertRaises(ValueError):
            run_benchmark(BenchmarkCase("B6", "negative tol", 1, 1, -1, 0))

    def test_empty_id_rejected(self):
        with self.assertRaises(ValueError):
            run_benchmark(BenchmarkCase(" ", "empty id", 1, 1))

    def test_suite_summary(self):
        s = run_benchmark_suite([
            BenchmarkCase("A", "pass", 2, 2),
            BenchmarkCase("B", "fail", 3, 2, absolute_tolerance=0, relative_tolerance=0),
        ])
        self.assertEqual((s["total"], s["passed"], s["failed"]), (2, 1, 1))

class TestReferenceModels(unittest.TestCase):
    def test_ideal_gas_reference(self):
        self.assertAlmostEqual(ideal_gas_pressure_pa(2, 287, 300, 0.5), 344400.0)

    def test_hydrostatic_reference(self):
        self.assertAlmostEqual(hydrostatic_pressure_pa(1000, 9.81, 10), 98100.0)

    def test_sensible_heat_reference(self):
        self.assertAlmostEqual(sensible_heat_j(2, 4180, 10), 83600.0)

    def test_darcy_laminar_reference(self):
        # f=64/Re; the pressure-drop function receives f already established from Re.
        self.assertAlmostEqual(darcy_laminar_pressure_drop_pa(0.064, 10, 0.1, 1000, 1), 3200.0)

    def test_lumped_transient_initial_condition(self):
        t = lumped_temperature_analytical_k(300, 290, 0, 100, 1000, 0)
        self.assertAlmostEqual(t, 300.0)

if __name__ == "__main__":
    unittest.main()
