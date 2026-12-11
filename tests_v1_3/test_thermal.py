import unittest
from v1_3.thermal_calculations import sensible_heat, heat_transfer_rate, thermal_energy_balance

class TestThermal(unittest.TestCase):
    def test_sensible_heat(self): self.assertAlmostEqual(sensible_heat(2,1000,300,350),100000)
    def test_cooling_heat_negative(self): self.assertAlmostEqual(sensible_heat(1,1000,350,300),-50000)
    def test_heat_rate(self): self.assertEqual(heat_transfer_rate(100,2,10),2000)
    def test_energy_balance(self): self.assertAlmostEqual(thermal_energy_balance(2,1000,300,500,100,10)["final_temperature_k"],302)
    def test_invalid_mass(self):
        with self.assertRaises(ValueError): sensible_heat(-1,1000,300,350)
