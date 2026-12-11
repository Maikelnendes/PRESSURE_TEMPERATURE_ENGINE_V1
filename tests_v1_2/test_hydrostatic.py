import unittest
from v1_2.hydrostatic import hydrostatic_pressure, hydrostatic_absolute_pressure

class TestHydrostatic(unittest.TestCase):
    def test_pressure(self):
        self.assertAlmostEqual(hydrostatic_pressure(1000, 10), 98066.5)
    def test_absolute(self):
        self.assertAlmostEqual(hydrostatic_absolute_pressure(101325, 1000, 10), 199391.5)
