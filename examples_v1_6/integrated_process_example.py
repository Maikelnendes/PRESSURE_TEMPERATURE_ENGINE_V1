from v1_4 import ProcessAnalysisInput
from v1_5 import BenchmarkCase
from v1_6 import IntegratedProcessInput, run_integrated_analysis
from v1_6.demo_adapters import ideal_gas_pressure_adapter, sensible_heat_adapter

def main():
    screening_input = ProcessAnalysisInput(
        process_id="PROCESS-INTEGRATED-01",
        pressure=1.25, pressure_min=0.20, pressure_max=1.50,
        temperature=365.0, temperature_min=280.0, temperature_max=380.0,
        pressure_basis="absolute",
    )
    cases = [
        BenchmarkCase("INT-REF-01", "Ideal gas demonstration", 344400, 344400,
                      1e-6, 1e-9, "Pa"),
        BenchmarkCase("INT-REF-02", "Sensible heat demonstration", 83600, 83600,
                      1e-6, 1e-9, "J"),
    ]
    data = IntegratedProcessInput(
        process_id="PROCESS-INTEGRATED-01",
        pressure_payload={
            "mass_kg": 2.0, "specific_gas_constant_j_kgk": 287.0,
            "temperature_k": 300.0, "volume_m3": 0.5
        },
        temperature_payload={
            "mass_kg": 2.0, "specific_heat_j_kgk": 4180.0,
            "delta_temperature_k": 10.0
        },
        screening_input=screening_input,
        benchmark_cases=cases,
    )
    result = run_integrated_analysis(
        data, ideal_gas_pressure_adapter, sensible_heat_adapter
    )
    print("=== V1.6 INTEGRATED PROCESS ENGINE ===")
    print(f"Process ID: {result.process_id}")
    print(f"Pressure calculation: {result.pressure_calculation.value:.2f} {result.pressure_calculation.unit}")
    print(f"Temperature calculation: {result.temperature_calculation.value:.2f} {result.temperature_calculation.unit}")
    print(f"Process screening: {result.screening_result.combined_status}")
    print(f"Benchmark: {result.benchmark_summary['passed']}/{result.benchmark_summary['total']} PASS")
    print("OVERALL CALCULATION TRACE:")
    for line in result.overall_calculation_trace:
        print(f"- {line}")
    print("\nDemo adapters use transparent equations; connect actual V1.0-V1.3 APIs only after interface review.")

if __name__ == "__main__":
    main()
