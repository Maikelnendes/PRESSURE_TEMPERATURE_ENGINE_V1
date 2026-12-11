import unittest
from unittest.mock import Mock
from v1_8_3.peng_robinson_engine import GasComponent
from v1_8_4.custom_fluid import CustomFluid
from v1_9_1.fluid_database import FluidRecord
from v1_9_5.integration_adapter import build_engine_request

class TestIntegrationAdapter(unittest.TestCase):
    def setUp(self):
        self.db = Mock()
        self.records = {
            "WATER": FluidRecord("WATER", "Water", "water_steam", data_source="fixture"),
            "METHANE": FluidRecord("METHANE", "Methane", "pure_gas",
                0.016043, 190.56, 4.5992, 0.011, "fixture"),
            "CUSTOM": FluidRecord("CUSTOM", "Custom gas", "custom_gas",
                0.020, 250.0, 5.0, 0.1, "fixture", "notes"),
            "MIX": FluidRecord("MIX", "Mixture", "gas_mixture", data_source="fixture"),
        }
        self.db.get.side_effect = self.records.get

    def test_water_mapping(self):
        r = build_engine_request(self.db, "WATER", 1.0, 300.0)
        self.assertEqual(r["fluid_type"], "water_steam_pt")

    def test_pure_gas_object(self):
        r = build_engine_request(self.db, "METHANE", 1.0, 300.0)
        self.assertEqual(r["fluid_type"], "pure_gas_pr")
        self.assertIsInstance(r["component"], GasComponent)

    def test_custom_gas_object(self):
        r = build_engine_request(self.db, "CUSTOM", 1.0, 300.0)
        self.assertEqual(r["fluid_type"], "custom_gas_pr")
        self.assertIsInstance(r["fluid"], CustomFluid)

    def test_mixture_requires_components(self):
        with self.assertRaisesRegex(ValueError, "requires non-empty"):
            build_engine_request(self.db, "MIX", 1.0, 300.0)

    def test_mixture_passes_caller_components(self):
        components = [{"fixture": "caller-owned"}]
        r = build_engine_request(self.db, "MIX", 1.0, 300.0, components=components)
        self.assertEqual(r["components"], components)
        self.assertEqual(r["fluid_type"], "gas_mixture_pr")

    def test_missing_record(self):
        with self.assertRaises(KeyError):
            build_engine_request(self.db, "UNKNOWN", 1.0, 300.0)

    def test_invalid_pressure(self):
        with self.assertRaises(ValueError):
            build_engine_request(self.db, "WATER", 0.0, 300.0)

if __name__ == "__main__":
    unittest.main()
