import unittest

from v1_8_7 import validate_fluid_request, validate_property_result


class TestValidation(unittest.TestCase):
    def test_valid_custom_request(self):
        request = {
            "fluid_type": "custom_gas_pr",
            "fluid": {"name": "Methane"},
            "pressure_mpa": 1.0,
            "temperature_k": 300.0,
        }
        self.assertTrue(validate_fluid_request(request))

    def test_unknown_fluid_type(self):
        with self.assertRaises(ValueError):
            validate_fluid_request({"fluid_type": "unknown"})

    def test_nonpositive_pressure(self):
        with self.assertRaises(ValueError):
            validate_fluid_request({
                "fluid_type": "custom_gas_pr",
                "fluid": {},
                "pressure_mpa": 0,
                "temperature_k": 300,
            })

    def test_empty_mixture(self):
        with self.assertRaises(ValueError):
            validate_fluid_request({
                "fluid_type": "gas_mixture_pr",
                "components": [],
                "pressure_mpa": 1,
                "temperature_k": 300,
            })

    def test_positive_density(self):
        report = validate_property_result({"density_kg_m3": 1.2})
        self.assertEqual(report["status"], "PASS")

    def test_negative_density(self):
        report = validate_property_result({"density_kg_m3": -1})
        self.assertEqual(report["status"], "FAIL")


if __name__ == "__main__":
    unittest.main()
