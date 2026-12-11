import unittest
from v1_7_1.fluid_catalog import FLUIDS, R_UNIVERSAL_J_MOL_K, get_fluid

class FluidCatalogTests(unittest.TestCase):
    def test_expected_fluid_choices(self):
        self.assertEqual(len(FLUIDS), 8)
        self.assertEqual({f.key for f in FLUIDS}, {"dry_air","nitrogen","oxygen","hydrogen","methane","steam","water","custom"})

    def test_specific_gas_constant_derived_from_molar_mass(self):
        n2 = get_fluid("nitrogen")
        self.assertAlmostEqual(n2.specific_gas_constant_j_kg_k, R_UNIVERSAL_J_MOL_K / 0.0280134, places=8)

    def test_steam_and_water_not_misclassified_as_ideal_gas(self):
        self.assertIsNone(get_fluid("steam").specific_gas_constant_j_kg_k)
        self.assertIsNone(get_fluid("water").specific_gas_constant_j_kg_k)
        self.assertNotEqual(get_fluid("steam").model, "ideal_gas")
        self.assertNotEqual(get_fluid("water").model, "ideal_gas")

    def test_unknown_fluid_rejected(self):
        with self.assertRaises(KeyError):
            get_fluid("unknown")

if __name__ == "__main__":
    unittest.main()
