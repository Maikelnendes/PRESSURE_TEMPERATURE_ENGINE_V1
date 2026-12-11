from v1_5 import BenchmarkCase, run_benchmark_suite
from v1_5.benchmark_engine import format_benchmark_report
from v1_5.reference_models import (
    ideal_gas_pressure_pa, hydrostatic_pressure_pa, sensible_heat_j,
    darcy_laminar_pressure_drop_pa, lumped_temperature_analytical_k
)

def main():
    # Reference cases use explicitly stated inputs and independent equation values.
    p_gas = ideal_gas_pressure_pa(2.0, 287.0, 300.0, 0.5)
    p_hydro = hydrostatic_pressure_pa(1000.0, 9.81, 10.0)
    q_heat = sensible_heat_j(2.0, 4180.0, 10.0)
    dp_darcy = darcy_laminar_pressure_drop_pa(0.064, 10.0, 0.1, 1000.0, 1.0)
    t0 = lumped_temperature_analytical_k(300.0, 290.0, 0.0, 100.0, 1000.0, 0.0)

    cases = [
        BenchmarkCase("REF-P-01", "Ideal-gas pressure", p_gas, 344400.0, 1e-6, 1e-9, "Pa"),
        BenchmarkCase("REF-P-02", "Hydrostatic pressure increment", p_hydro, 98100.0, 1e-6, 1e-9, "Pa"),
        BenchmarkCase("REF-T-01", "Sensible heat", q_heat, 83600.0, 1e-6, 1e-9, "J"),
        BenchmarkCase("REF-P-03", "Darcy laminar pressure drop (given f)", dp_darcy, 3200.0, 1e-6, 1e-9, "Pa"),
        BenchmarkCase("REF-T-02", "Lumped transient initial condition", t0, 300.0, 1e-9, 1e-9, "K"),
    ]
    suite = run_benchmark_suite(cases)
    print(format_benchmark_report(suite))
    print("\nNote: these are equation-level reference checks, not validation of a plant model.")

if __name__ == "__main__":
    main()
