import unittest
from v1_2.pressure_units import convert_pressure, gauge_to_absolute, absolute_to_gauge

class TestPressureUnits(unittest.TestCase):
    def test_bar_to_kpa(self):
        self.assertAlmostEqual(convert_pressure(1, "bar", "kPa"), 100)
    def test_gauge_absolute(self):
        self.assertAlmostEqual(gauge_to_absolute(100000), 201325)
        self.assertAlmostEqual(absolute_to_gauge(201325), 100000)
    def test_bad_unit(self):
        with self.assertRaises(ValueError):
            convert_pressure(1, "atm", "bar")
