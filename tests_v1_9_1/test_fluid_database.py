import tempfile, unittest
from pathlib import Path
from v1_9_1 import FluidDatabase, FluidRecord

class TestFluidDatabase(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.db = FluidDatabase(Path(self.tmp.name) / "fluids.sqlite")
        self.record = FluidRecord("CH4","Methane","pure_gas",0.016043,190.56,4.5992,0.011,
                                  "User-verified reference dataset")
    def tearDown(self): self.tmp.cleanup()
    def test_add_get(self):
        self.db.add(self.record); self.assertEqual(self.db.get("CH4").name,"Methane")
    def test_duplicate_rejected(self):
        self.db.add(self.record)
        with self.assertRaises(Exception): self.db.add(self.record)
    def test_update_search_delete(self):
        self.db.add(self.record); self.db.update("CH4",name="Methane gas")
        self.assertEqual(len(self.db.search("Methane")),1)
        self.assertTrue(self.db.delete("CH4")); self.assertIsNone(self.db.get("CH4"))
    def test_source_required(self):
        with self.assertRaises(ValueError):
            FluidRecord("X","X","pure_gas",data_source="").validate()
    def test_property_request(self):
        self.db.add(self.record)
        req=self.db.to_property_request("CH4",1.0,300.0)
        self.assertEqual(req["fluid_type"],"pure_gas")
        self.assertEqual(req["component"]["molar_mass_kg_mol"],0.016043)

if __name__ == "__main__": unittest.main()
