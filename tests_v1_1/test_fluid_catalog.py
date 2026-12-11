import unittest
from v1_1.fluid_models import FluidProperties
from v1_1.fluid_catalog import FluidCatalog

class FluidCatalogTests(unittest.TestCase):
    def test_add_and_get_case_insensitive(self):
        fluid = FluidProperties("Custom Water", "incompressible_liquid", 998, 4180, 293.15, 101325)
        catalog = FluidCatalog()
        catalog.add(fluid)
        self.assertEqual(catalog.get("custom water"), fluid)
        self.assertEqual(len(catalog), 1)

    def test_reject_invalid_fluid(self):
        fluid = FluidProperties("Bad", "ideal_gas", 0, 1000, 300, 101325, 287)
        with self.assertRaises(ValueError):
            FluidCatalog().add(fluid)

if __name__ == "__main__":
    unittest.main()
