import unittest

from v1_6_2.legacy_adapters import (
    run_v10_ideal_gas_pressure, run_v10_sensible_heat,
    run_v11_gas_pressure, run_v12_gas_pressure, run_v12_hydrostatic, run_v12_darcy_weisbach,
    run_v13_sensible_heat, run_v13_thermal_energy_balance, run_v13_lumped_transient,
    run_v14_process_screening, run_v15_benchmark,
)


class LegacyAdapterTests(unittest.TestCase):
    def test_v10_pressure_calls_original_engine_and_trace_matches(self):
        out = run_v10_ideal_gas_pressure(2, 287, 0.5, 300)
        self.assertAlmostEqual(out.engine_result.pressure_pa, 344400)
        self.assertEqual(out.trace.result_value, out.engine_result.pressure_pa)
        self.assertEqual(out.trace.formula_id, 'P001')

    def test_v10_sensible_heat(self):
        out = run_v10_sensible_heat(2, 4180, 10)
        self.assertAlmostEqual(out.engine_result, 83600)
        self.assertEqual(out.trace.result_value, 83600)

    def test_v11_real_gas_uses_user_z(self):
        from v1_1.fluid_models import FluidProperties
        fluid = FluidProperties(name='TEST', model='real_gas', density_kg_m3=1.2,
            specific_heat_j_kg_k=1000, reference_temperature_k=300,
            reference_pressure_pa=101325, specific_gas_constant_j_kg_k=287,
            compressibility_factor_z=0.95)
        out = run_v11_gas_pressure(fluid, 2, 0.5, 300)
        self.assertAlmostEqual(out.engine_result.pressure_absolute_pa, 327180)
        self.assertEqual(out.trace.result_value, out.engine_result.pressure_absolute_pa)

    def test_v12_real_gas_facade(self):
        out = run_v12_gas_pressure(2, 287, 300, 0.5, compressibility_z=0.95)
        self.assertAlmostEqual(out.engine_result, 327180)
        self.assertEqual(out.trace.result_value, out.engine_result)

    def test_v12_hydrostatic(self):
        out = run_v12_hydrostatic(1000, 10)
        self.assertAlmostEqual(out.engine_result, 98066.5)
        self.assertEqual(out.trace.result_value, out.engine_result)

    def test_v12_darcy(self):
        out = run_v12_darcy_weisbach(1000, 2, 0.1, 10, 0.001, minor_loss_k=1)
        self.assertAlmostEqual(out.trace.result_value, out.engine_result['total_pressure_drop_pa'])

    def test_v13_sensible_heat(self):
        out = run_v13_sensible_heat(2, 4180, 300, 310)
        self.assertAlmostEqual(out.engine_result, 83600)
        self.assertEqual(out.trace.result_value, out.engine_result)

    def test_v13_thermal_energy_balance(self):
        out = run_v13_thermal_energy_balance(2, 4180, 300, 5000, 1000, 60)
        self.assertAlmostEqual(out.trace.result_value, out.engine_result['final_temperature_k'])

    def test_v13_lumped_transient(self):
        out = run_v13_lumped_transient(350, 300, 100, 10000, 60)
        self.assertAlmostEqual(out.trace.result_value, out.engine_result['final_temperature_k'])

    def test_v14_screening(self):
        from v1_4.process_analysis import ProcessAnalysisInput
        data = ProcessAnalysisInput(pressure=1.25, temperature=365, pressure_min=0.2,
            pressure_max=1.5, temperature_min=280, temperature_max=380)
        out = run_v14_process_screening(data)
        self.assertEqual(out.engine_result.combined_status, 'NORMAL')
        self.assertEqual(out.trace.result_value, 'NORMAL')

    def test_v15_benchmark(self):
        from v1_5.benchmark_engine import BenchmarkCase
        out = run_v15_benchmark(BenchmarkCase('B-TEST', 'simple', 10, 10, unit='Pa'))
        self.assertTrue(out.engine_result.passed)
        self.assertEqual(out.trace.status, 'PASS')


if __name__ == '__main__':
    unittest.main()
