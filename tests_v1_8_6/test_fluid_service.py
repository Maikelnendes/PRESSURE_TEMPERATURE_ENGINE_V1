
import unittest

from v1_8_6 import calculate_fluid_properties
from v1_8_5 import MixtureComponent


class TestService(unittest.TestCase):

    def test_unknown(self):
        with self.assertRaises(ValueError):
            calculate_fluid_properties({
                "fluid_type": "x"
            })

    def test_mixture(self):
        component = MixtureComponent(
            "Methane",
            1,
            190.56,
            4.5992,
            0.011,
            0.016043
        )

        result = calculate_fluid_properties({
            "fluid_type": "gas_mixture_pr",
            "components": [component],
            "pressure_mpa": 1,
            "temperature_k": 300
        })

        self.assertIsInstance(result, dict)
        self.assertGreater(result["density_kg_m3"], 0)

    def test_custom(self):
        fluid = {
            "name": "Methane",
            "critical_temperature_k": 190.56,
            "critical_pressure_mpa": 4.5992,
            "acentric_factor": 0.011,
            "molar_mass_kg_mol": 0.016043,
            "data_source": "test"
        }

        result = calculate_fluid_properties({
            "fluid_type": "custom_gas_pr",
            "fluid": fluid,
            "pressure_mpa": 1,
            "temperature_k": 300
        })

        self.assertIsInstance(result, dict)
        self.assertGreater(result["density_kg_m3"], 0)


if __name__ == "__main__":
    unittest.main()
