import unittest
from v1_3.safety_engine import check_temperature_limit

class TestSafety(unittest.TestCase):
    def test_normal(self): self.assertEqual(check_temperature_limit(350,400,250)["status"],"NORMAL")
    def test_high(self): self.assertEqual(check_temperature_limit(450,400,250)["status"],"ABOVE_MAXIMUM")
    def test_low(self): self.assertEqual(check_temperature_limit(200,400,250)["status"],"BELOW_MINIMUM")
    def test_bad_limits(self):
        with self.assertRaises(ValueError): check_temperature_limit(300,250,250)
