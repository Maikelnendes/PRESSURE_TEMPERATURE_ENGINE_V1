import unittest
from v1_7.calculation_registry import CALCULATIONS, get_calculation, execute_calculation

class RegistryTests(unittest.TestCase):
    def test_registry_has_expected_calculations(self):
        self.assertGreaterEqual(len(CALCULATIONS), 8)
        self.assertEqual(get_calculation("ideal_gas_pressure").adapter_name, "run_v10_ideal_gas_pressure")

    def test_unknown_calculation_rejected(self):
        with self.assertRaises(KeyError):
            get_calculation("not_a_calculation")

    def test_missing_input_rejected(self):
        with self.assertRaises(ValueError):
            execute_calculation("ideal_gas_pressure", {"mass_kg": 2.0})

    def test_dispatch_calls_original_engine_and_trace(self):
        execution = execute_calculation("ideal_gas_pressure", {
            "mass_kg": 2.0,
            "specific_gas_constant_j_kg_k": 287.0,
            "volume_m3": 0.5,
            "temperature_k": 300.0,
        })
        self.assertAlmostEqual(execution.engine_result.pressure_pa, 344400.0)
        self.assertEqual(execution.trace.formula_id, "P001")
        self.assertEqual(execution.trace.result_value, 344400.0)

    def test_sensible_heat_dispatch(self):
        execution = execute_calculation("sensible_heat", {
            "mass_kg": 2.0,
            "specific_heat_j_kg_k": 4180.0,
            "initial_temperature_k": 300.0,
            "final_temperature_k": 310.0,
        })
        self.assertAlmostEqual(execution.trace.result_value, 83600.0)

if __name__ == "__main__":
    unittest.main()
