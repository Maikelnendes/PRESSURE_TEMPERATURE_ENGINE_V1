import unittest
from v1_2.darcy_weisbach import calculate_darcy_weisbach, darcy_friction_factor

class TestDarcy(unittest.TestCase):
    def test_laminar_factor(self):
        f, _ = darcy_friction_factor(1000, 0.001)
        self.assertAlmostEqual(f, 0.064)
    def test_darcy_calculation(self):
        result = calculate_darcy_weisbach(1000, 1.0, 0.1, 10, 0.001, 0.0001, 2.0)
        self.assertGreater(result["total_pressure_drop_pa"], 0)
        self.assertEqual(len(result["calculation_trace"]), 7)
    def test_transitional_rejected(self):
        with self.assertRaises(ValueError):
            darcy_friction_factor(3000, 0.001)
