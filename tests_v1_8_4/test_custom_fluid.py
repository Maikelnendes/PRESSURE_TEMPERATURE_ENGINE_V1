import tempfile, unittest
from pathlib import Path
from v1_8_4.custom_fluid import CustomFluid, validate_custom_fluid
from v1_8_4.catalog import save_fluid, load_fluid, list_fluids, delete_fluid

class TestCustomFluid(unittest.TestCase):
    def setUp(self):
        self.f = CustomFluid("Methane Custom", 190.56, 4.5992, .011, .016043, "Reference data")
        self.tmp = tempfile.TemporaryDirectory(); self.path = Path(self.tmp.name)/"db.json"
    def tearDown(self): self.tmp.cleanup()
    def test_valid(self): self.assertEqual(validate_custom_fluid(self.f), [])
    def test_source_required(self):
        f = CustomFluid("X", 100, 1, .1, .02, "")
        self.assertTrue(validate_custom_fluid(f))
    def test_roundtrip(self):
        save_fluid(self.f, self.path); self.assertEqual(load_fluid(self.f.name, self.path), self.f)
    def test_duplicate(self):
        save_fluid(self.f, self.path)
        with self.assertRaises(FileExistsError): save_fluid(self.f, self.path)
    def test_list_delete(self):
        save_fluid(self.f, self.path); self.assertEqual(list_fluids(self.path), [self.f.name])
        self.assertTrue(delete_fluid(self.f.name, self.path))
if __name__ == "__main__": unittest.main()
