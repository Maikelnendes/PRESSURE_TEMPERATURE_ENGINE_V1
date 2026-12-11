import unittest
from core.temperature_engine import sensible_heat, temperature_after_heat

class TemperatureTests(unittest.TestCase):
    def test_sensible_heat(self):
        self.assertAlmostEqual(sensible_heat(2, 1000, 10), 20000)
    def test_temperature_rise(self):
        result = temperature_after_heat(2, 1000, 300, 20000)
        self.assertAlmostEqual(result.final_temperature_k, 310)

if __name__ == "__main__":
    unittest.main()
