import unittest
from v1_8_2.water_properties_engine import (
    calculate_saturation_by_pressure,
    calculate_saturation_by_temperature,
    calculate_mixture_by_quality,
    calculate_quality_from_enthalpy,
)


class TestWaterPropertiesEngine(unittest.TestCase):
    def test_saturation_by_pressure(self):
        result = calculate_saturation_by_pressure(1.0)
        self.assertAlmostEqual(result["saturation_temperature_k"], 453.0, delta=1.0)
        self.assertEqual(result["saturated_liquid"].quality, 0.0)
        self.assertEqual(result["saturated_vapor"].quality, 1.0)
        self.assertGreater(result["saturated_vapor"].enthalpy_kj_kg,
                           result["saturated_liquid"].enthalpy_kj_kg)

    def test_saturation_by_temperature(self):
        result = calculate_saturation_by_temperature(453.0356)
        self.assertAlmostEqual(result["saturation_pressure_mpa"], 1.0, delta=0.01)

    def test_two_phase_quality(self):
        result = calculate_mixture_by_quality(1.0, 0.5)
        self.assertEqual(result.phase, "two_phase")
        self.assertAlmostEqual(result.quality, 0.5)
        self.assertIsNone(result.cp_kj_kg_k)
        self.assertIsNone(result.cv_kj_kg_k)

    def test_quality_from_enthalpy(self):
        sat = calculate_saturation_by_pressure(1.0)
        hf = sat["saturated_liquid"].enthalpy_kj_kg
        hg = sat["saturated_vapor"].enthalpy_kj_kg
        h = hf + 0.25 * (hg - hf)
        self.assertAlmostEqual(calculate_quality_from_enthalpy(1.0, h), 0.25, places=7)

    def test_invalid_pressure_low(self):
        with self.assertRaises(ValueError):
            calculate_saturation_by_pressure(0.0)

    def test_invalid_pressure_critical(self):
        with self.assertRaises(ValueError):
            calculate_saturation_by_pressure(22.064)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            calculate_saturation_by_temperature(700.0)

    def test_invalid_quality(self):
        with self.assertRaises(ValueError):
            calculate_mixture_by_quality(1.0, 1.2)

    def test_enthalpy_outside_mixture_range(self):
        with self.assertRaises(ValueError):
            calculate_quality_from_enthalpy(1.0, 500.0)


if __name__ == "__main__":
    unittest.main()
