import unittest
from v1_4 import ProcessAnalysisInput, analyze_process_state

class TestProcessAnalysis(unittest.TestCase):
    def make(self, **kwargs):
        values = dict(pressure=1.0, temperature=320.0,
                      pressure_min=0.2, pressure_max=2.0,
                      temperature_min=280.0, temperature_max=400.0)
        values.update(kwargs)
        return ProcessAnalysisInput(**values)

    def test_normal_state(self):
        result = analyze_process_state(self.make())
        self.assertEqual(result.combined_status, "NORMAL")
        self.assertTrue(result.within_all_limits)

    def test_pressure_high(self):
        result = analyze_process_state(self.make(pressure=2.1))
        self.assertEqual(result.pressure_status, "PRESSURE_HIGH")
        self.assertEqual(result.combined_status, "PRESSURE_LIMIT_EXCEEDED")

    def test_pressure_low(self):
        result = analyze_process_state(self.make(pressure=0.1))
        self.assertEqual(result.pressure_status, "PRESSURE_LOW")

    def test_temperature_high(self):
        result = analyze_process_state(self.make(temperature=410))
        self.assertEqual(result.combined_status, "TEMPERATURE_LIMIT_EXCEEDED")

    def test_temperature_low(self):
        result = analyze_process_state(self.make(temperature=270))
        self.assertEqual(result.temperature_status, "TEMPERATURE_LOW")

    def test_both_outside(self):
        result = analyze_process_state(self.make(pressure=2.1, temperature=410))
        self.assertEqual(result.combined_status, "PRESSURE_AND_TEMPERATURE_LIMIT_EXCEEDED")

    def test_exact_boundaries_are_inclusive(self):
        result = analyze_process_state(self.make(pressure=0.2, temperature=400))
        self.assertTrue(result.within_all_limits)

    def test_gauge_pressure_conversion(self):
        result = analyze_process_state(self.make(
            pressure=0.5, pressure_min=0.1, pressure_max=1.0,
            pressure_basis="gauge", atmospheric_pressure_pa=100000.0))
        self.assertAlmostEqual(result.pressure_abs_pa, 600000.0)
        self.assertTrue(result.within_pressure_limits)

    def test_invalid_pressure_basis(self):
        with self.assertRaises(ValueError):
            analyze_process_state(self.make(pressure_basis="unknown"))

    def test_invalid_limit_order(self):
        with self.assertRaises(ValueError):
            analyze_process_state(self.make(pressure_min=2.0, pressure_max=1.0))

    def test_non_finite_value(self):
        with self.assertRaises(ValueError):
            analyze_process_state(self.make(temperature=float("nan")))

    def test_negative_absolute_pressure_rejected(self):
        with self.assertRaises(ValueError):
            analyze_process_state(self.make(pressure=-0.1, pressure_basis="absolute"))

    def test_trace_is_populated(self):
        result = analyze_process_state(self.make(process_id="UNIT-01"))
        self.assertTrue(any("Combined screening status" in line for line in result.calculation_trace))

if __name__ == "__main__":
    unittest.main()
