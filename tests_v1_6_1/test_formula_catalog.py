import unittest
from v1_6_1.formula_catalog import FORMULAS, get_formula, list_formulas
class FormulaCatalogTests(unittest.TestCase):
 def test_catalog_has_expected_entries(self): self.assertGreaterEqual(len(FORMULAS), 25)
 def test_lookup(self): self.assertEqual(get_formula('P001').result_unit, 'Pa')
 def test_filter(self): self.assertTrue(all(x.category == 'Pressure' for x in list_formulas('Pressure')))
 def test_unknown(self):
  with self.assertRaises(KeyError): get_formula('NOPE')
if __name__ == '__main__': unittest.main()
