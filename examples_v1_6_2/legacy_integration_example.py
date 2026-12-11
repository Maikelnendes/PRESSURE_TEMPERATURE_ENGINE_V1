"""Demonstrate V1.6.2 calling the real V1.0 engine and attaching a trace."""
from v1_6_2 import run_v10_ideal_gas_pressure

execution = run_v10_ideal_gas_pressure(
    mass_kg=2.0,
    specific_gas_constant_j_kg_k=287.0,
    volume_m3=0.5,
    temperature_k=300.0,
)

print('=== V1.6.2 LEGACY ENGINE INTEGRATION ===')
print('Original engine result:', execution.engine_result)
print('\n=== STRUCTURED FORMULA TRACE ===')
print(execution.trace.to_text())
