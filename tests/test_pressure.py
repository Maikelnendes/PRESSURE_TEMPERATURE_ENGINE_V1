import unittest
from core.pressure_engine import ideal_gas_pressure, temperature_from_ideal_gas

class PressureTests(unittest.TestCase):
    def test_ideal_gas_pressure(self):
        result = ideal_gas_pressure(1.0, 287.0, 1.0, 300.0)
        self.assertAlmostEqual(result.pressure_pa, 86100.0)
    def test_inverse_temperature(self):
        t = temperature_from_ideal_gas(86100.0, 1.0, 287.0, 1.0)
        self.assertAlmostEqual(t, 300.0)
    def test_reject_zero_volume(self):
        with self.assertRaises(ValueError):
            ideal_gas_pressure(1, 287, 0, 300)

if __name__ == "__main__":
    unittest.main()
