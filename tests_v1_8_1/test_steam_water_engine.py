import unittest
from v1_8_1.steam_water_engine import IAPWS_AVAILABLE, calculate_water_steam_pt, calculate_saturated_state

@unittest.skipUnless(IAPWS_AVAILABLE, "iapws is not installed")
class TestSteamWaterEngine(unittest.TestCase):
    def test_compressed_water(self):
        r = calculate_water_steam_pt(3.0, 300.0)
        self.assertAlmostEqual(r.density_kg_m3, 997.852940098482, places=5)
        self.assertAlmostEqual(r.enthalpy_kj_kg, 115.331273021439, places=5)
        self.assertEqual(r.phase, "compressed_liquid")

    def test_superheated_steam(self):
        r = calculate_water_steam_pt(1.0, 500.0)
        self.assertAlmostEqual(r.density_kg_m3, 4.532542418074, places=5)
        self.assertAlmostEqual(r.enthalpy_kj_kg, 2891.276564636, places=4)
        self.assertEqual(r.phase, "superheated_vapor")

    def test_saturated_liquid(self):
        self.assertEqual(calculate_saturated_state(1.0, 0).phase, "saturated_liquid")

    def test_saturated_vapor(self):
        self.assertEqual(calculate_saturated_state(1.0, 1).phase, "saturated_vapor")

    def test_two_phase(self):
        self.assertEqual(calculate_saturated_state(1.0, 0.5).phase, "two_phase_mixture")

    def test_invalid_pressure(self):
        with self.assertRaises(ValueError):
            calculate_water_steam_pt(0, 300)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            calculate_water_steam_pt(1, -1)

    def test_invalid_quality(self):
        with self.assertRaises(ValueError):
            calculate_saturated_state(1, 1.1)

if __name__ == "__main__":
    unittest.main()
