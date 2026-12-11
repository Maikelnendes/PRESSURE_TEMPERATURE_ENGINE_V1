from core.pressure_engine import ideal_gas_pressure
from core.temperature_engine import temperature_after_heat
from core.safety_engine import assess_pressure_temperature
from calculation.unit_conversion import celsius_to_kelvin, bar_to_pa

# Illustrative ideal-gas example only. Replace with validated project data.
mass = 2.0                  # kg
gas_constant = 287.0        # J/(kg K), illustrative air-like value
volume = 0.50               # m3
initial_temp = celsius_to_kelvin(25.0)
pressure = ideal_gas_pressure(mass, gas_constant, volume, initial_temp)

thermal = temperature_after_heat(
    mass_kg=2.0,
    specific_heat_j_kg_k=1005.0,
    initial_temperature_k=initial_temp,
    net_heat_j=100000.0
)

checks = assess_pressure_temperature(
    pressure_pa=pressure.pressure_pa,
    pressure_design_pa=bar_to_pa(5.0),  # same absolute-pressure basis for this demo
    temperature_k=thermal.final_temperature_k,
    temperature_design_k=celsius_to_kelvin(120.0)
)

print(f"Pressure: {pressure.pressure_bar:.4f} bar(a)")
print(f"Temperature after heat input: {thermal.final_temperature_k:.2f} K")
for name, result in checks.items():
    print(f"{name}: {result.status} ({result.utilization:.1%})")
