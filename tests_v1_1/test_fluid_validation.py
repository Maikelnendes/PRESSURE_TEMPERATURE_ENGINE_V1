import unittest
from v1_1.fluid_models import FluidProperties
from v1_1.fluid_validation import validate_fluid_properties

class FluidValidationTests(unittest.TestCase):
    def make_gas(self, **overrides):
        data = dict(name="Demo Gas", model="ideal_gas", density_kg_m3=1.2,
                    specific_heat_j_kg_k=1005.0, reference_temperature_k=300.0,
                    reference_pressure_pa=101325.0, specific_gas_constant_j_kg_k=287.0)
        data.update(overrides)
        return FluidProperties(**data)

    def test_valid_ideal_gas(self):
        self.assertTrue(validate_fluid_properties(self.make_gas()).valid)

    def test_invalid_density(self):
        self.assertFalse(validate_fluid_properties(self.make_gas(density_kg_m3=0)).valid)

    def test_ideal_gas_rejects_z_not_one(self):
        self.assertFalse(validate_fluid_properties(self.make_gas(compressibility_factor_z=0.9)).valid)

    def test_real_gas_requires_z(self):
        fluid = self.make_gas(model="real_gas", compressibility_factor_z=None)
        self.assertFalse(validate_fluid_properties(fluid).valid)

    def test_liquid_does_not_require_gas_constant(self):
        fluid = FluidProperties(name="Custom Liquid", model="incompressible_liquid",
            density_kg_m3=950, specific_heat_j_kg_k=3800,
            reference_temperature_k=293.15, reference_pressure_pa=101325)
        self.assertTrue(validate_fluid_properties(fluid).valid)

if __name__ == "__main__":
    unittest.main()
