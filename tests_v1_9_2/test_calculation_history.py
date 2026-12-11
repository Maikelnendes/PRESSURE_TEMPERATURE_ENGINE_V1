import tempfile, unittest
from pathlib import Path
from v1_9_2 import CalculationHistory

class TestHistory(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory()
        self.history=CalculationHistory(Path(self.tmp.name)/"history.sqlite")
    def tearDown(self): self.tmp.cleanup()
    def test_add_get_json(self):
        item=self.history.add("pressure","V1.8.6","Test",{"p":1},{"rho":2},[{"formula":"x"}])
        self.assertEqual(item["inputs"]["p"],1)
        self.assertEqual(self.history.get(item["calculation_id"])["results"]["rho"],2)
    def test_list_filter_search_delete(self):
        item=self.history.add("thermal","V1.8.6","Heater duty",{}, {})
        self.assertEqual(len(self.history.list(category="thermal")),1)
        self.assertEqual(len(self.history.search("Heater")),1)
        self.assertTrue(self.history.delete(item["calculation_id"]))
    def test_invalid_limit(self):
        with self.assertRaises(ValueError): self.history.list(0)

if __name__ == "__main__": unittest.main()
