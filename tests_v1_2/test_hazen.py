import unittest
from v1_2.hazen_williams import calculate_hazen_williams

class TestHazen(unittest.TestCase):
    def test_water_pipe(self):
        result = calculate_hazen_williams(0.01, 0.1, 100, 130)
        self.assertGreater(result["head_loss_m"], 0)
        self.assertAlmostEqual(result["pressure_drop_pa"], 998.2 * 9.80665 * result["head_loss_m"])
    def test_zero_flow(self):
        self.assertEqual(calculate_hazen_williams(0, 0.1, 100)["pressure_drop_pa"], 0)
