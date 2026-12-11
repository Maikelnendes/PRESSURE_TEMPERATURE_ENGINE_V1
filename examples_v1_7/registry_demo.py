"""Headless smoke example for the V1.7 calculation dispatcher."""
from v1_7.calculation_registry import execute_calculation

result = execute_calculation("ideal_gas_pressure", {
    "mass_kg": 2.0,
    "specific_gas_constant_j_kg_k": 287.0,
    "volume_m3": 0.5,
    "temperature_k": 300.0,
})
print("=== V1.7 CALCULATION DISPATCHER ===")
print(f"Engine pressure: {result.engine_result.pressure_pa:.1f} Pa")
print("\n=== FORMULA TRACE ===")
print(result.trace.to_text())
