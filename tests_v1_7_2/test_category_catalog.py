import unittest
from v1_7_2.category_catalog import CATEGORIES, get_category
from v1_7.calculation_registry import CALCULATIONS

class CategoryCatalogTests(unittest.TestCase):
    def test_five_requested_categories_exist_in_order(self):
        self.assertEqual(
            [c.label for c in CATEGORIES],
            ["Pressure Calculation", "Temperature Calculation", "Fluid Flow Calculation",
             "Thermodynamic Analysis", "Safety Limit Analysis"],
        )

    def test_all_runnable_keys_exist_in_registry(self):
        known = {item.key for item in CALCULATIONS}
        for category in CATEGORIES:
            for key in category.calculation_keys:
                self.assertIn(key, known)

    def test_thermodynamic_and_safety_are_explicitly_reserved(self):
        self.assertEqual(get_category("thermodynamic").calculation_keys, ())
        self.assertEqual(get_category("safety").calculation_keys, ())
        self.assertTrue(get_category("thermodynamic").availability_note)
        self.assertTrue(get_category("safety").availability_note)

    def test_unknown_category_rejected(self):
        with self.assertRaises(KeyError):
            get_category("unknown")

if __name__ == "__main__":
    unittest.main()
