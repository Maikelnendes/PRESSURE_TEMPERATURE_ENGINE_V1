import unittest
from types import SimpleNamespace
from v1_6 import CalculationOutput, IntegratedProcessInput, run_integrated_analysis
from v1_6.demo_adapters import ideal_gas_pressure_adapter, sensible_heat_adapter

def fake_screen(_):
    return SimpleNamespace(combined_status="NORMAL")

def fake_benchmark(cases):
    return {"total": len(cases), "passed": len(cases), "failed": 0}

class TestIntegratedEngine(unittest.TestCase):
    def make_data(self, cases=None):
        return IntegratedProcessInput(
            process_id="INT-01",
            pressure_payload={"mass_kg": 2, "specific_gas_constant_j_kgk": 287,
                              "temperature_k": 300, "volume_m3": 0.5},
            temperature_payload={"mass_kg": 2, "specific_heat_j_kgk": 4180,
                                 "delta_temperature_k": 10},
            screening_input={"dummy": True},
            benchmark_cases=cases
        )

    def test_integrates_calculations_and_screening(self):
        result = run_integrated_analysis(
            self.make_data(), ideal_gas_pressure_adapter, sensible_heat_adapter,
            screening_function=fake_screen
        )
        self.assertAlmostEqual(result.pressure_calculation.value, 344400)
        self.assertAlmostEqual(result.temperature_calculation.value, 83600)
        self.assertEqual(result.screening_result.combined_status, "NORMAL")

    def test_integrates_benchmark_summary(self):
        result = run_integrated_analysis(
            self.make_data([1, 2]), ideal_gas_pressure_adapter, sensible_heat_adapter,
            screening_function=fake_screen, benchmark_function=fake_benchmark
        )
        self.assertEqual(result.benchmark_summary["passed"], 2)

    def test_trace_contains_both_calculation_paths(self):
        result = run_integrated_analysis(
            self.make_data(), ideal_gas_pressure_adapter, sensible_heat_adapter,
            screening_function=fake_screen
        )
        joined = "\n".join(result.overall_calculation_trace)
        self.assertIn("Pressure result", joined)
        self.assertIn("Temperature result", joined)

    def test_invalid_adapter_output_type_rejected(self):
        with self.assertRaises(TypeError):
            run_integrated_analysis(
                self.make_data(), lambda _: 123, sensible_heat_adapter,
                screening_function=fake_screen
            )

    def test_non_finite_adapter_output_rejected(self):
        with self.assertRaises(ValueError):
            run_integrated_analysis(
                self.make_data(), lambda _: CalculationOutput(float("nan"), "Pa"),
                sensible_heat_adapter, screening_function=fake_screen
            )

    def test_missing_unit_rejected(self):
        with self.assertRaises(ValueError):
            run_integrated_analysis(
                self.make_data(), lambda _: CalculationOutput(10, ""),
                sensible_heat_adapter, screening_function=fake_screen
            )

    def test_empty_process_id_rejected(self):
        d = self.make_data()
        d = IntegratedProcessInput("", d.pressure_payload, d.temperature_payload, d.screening_input)
        with self.assertRaises(ValueError):
            run_integrated_analysis(d, ideal_gas_pressure_adapter, sensible_heat_adapter,
                                    screening_function=fake_screen)

    def test_units_are_preserved_without_implicit_conversion(self):
        result = run_integrated_analysis(
            self.make_data(), ideal_gas_pressure_adapter, sensible_heat_adapter,
            screening_function=fake_screen
        )
        self.assertEqual(result.pressure_calculation.unit, "Pa")
        self.assertEqual(result.temperature_calculation.unit, "J")

if __name__ == "__main__":
    unittest.main()
