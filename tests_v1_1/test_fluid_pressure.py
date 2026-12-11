import unittest
from v1_1.fluid_models import FluidProperties
from v1_1.fluid_property_engine import calculate_gas_pressure

class FluidPressureTests(unittest.TestCase):
    def test_ideal_gas_z_one(self):
        fluid = FluidProperties("Demo", "ideal_gas", 1.2, 1005, 300, 101325, 287)
        result = calculate_gas_pressure(fluid, 1, 1, 300)
        self.assertAlmostEqual(result.pressure_absolute_pa, 86100)
        self.assertIn("P_abs", result.equation)

    def test_real_gas_uses_z(self):
        fluid = FluidProperties("Demo real", "real_gas", 1.2, 1005, 300, 101325, 287, 0.9)
        result = calculate_gas_pressure(fluid, 1, 1, 300)
        self.assertAlmostEqual(result.pressure_absolute_pa, 77490)

    def test_liquid_not_supported_by_gas_eos(self):
        fluid = FluidProperties("Liquid", "incompressible_liquid", 950, 3800, 293.15, 101325)
        with self.assertRaises(ValueError):
            calculate_gas_pressure(fluid, 1, 1, 300)

if __name__ == "__main__":
    unittest.main()
