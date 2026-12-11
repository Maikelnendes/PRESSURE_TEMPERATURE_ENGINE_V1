import unittest
from v1_3.transient_engine import lumped_temperature_after_time, explicit_euler_step

class TestTransient(unittest.TestCase):
    def test_cooling(self):
        r=lumped_temperature_after_time(400,300,100,10000,100)
        self.assertGreater(r["final_temperature_k"],300); self.assertLess(r["final_temperature_k"],400)
        self.assertEqual(r["time_constant_s"],100)
    def test_heating(self):
        self.assertGreater(lumped_temperature_after_time(300,300,100,10000,100,1000)["final_temperature_k"],300)
    def test_euler(self): self.assertAlmostEqual(explicit_euler_step(400,300,100,10000,0,10),390)
    def test_invalid_time(self):
        with self.assertRaises(ValueError): lumped_temperature_after_time(400,300,100,10000,-1)
