import unittest
from v1_2.pressure_engine import ideal_gas_pressure, real_gas_pressure

class TestGasPressure(unittest.TestCase):
    def test_ideal_gas(self):
        self.assertAlmostEqual(ideal_gas_pressure(2, 287, 300, 0.5), 344400)
    def test_real_gas(self):
        self.assertAlmostEqual(real_gas_pressure(2, 0.95, 287, 300, 0.5), 327180)
