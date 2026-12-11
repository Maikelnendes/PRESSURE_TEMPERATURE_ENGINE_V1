from v1_1.fluid_models import FluidProperties
from v1_1.fluid_property_engine import validate_and_summarize, calculate_gas_pressure
from v1_1.fluid_catalog import FluidCatalog

# Demonstration data only; do not use as certified properties for plant design.
custom_gas = FluidProperties(
    name="CUSTOM_GAS_DEMO",
    model="real_gas",
    density_kg_m3=1.15,
    specific_heat_j_kg_k=1020.0,
    reference_temperature_k=300.0,
    reference_pressure_pa=101325.0,
    specific_gas_constant_j_kg_k=287.0,
    compressibility_factor_z=0.95,
    source="illustrative_example",
    notes="Illustrative values solely for software testing."
)

catalog = FluidCatalog()
catalog.add(custom_gas)
summary = validate_and_summarize(catalog.get("CUSTOM_GAS_DEMO"))
print("FLUID:", summary["fluid_name"])
print("MODEL:", summary["model"])
print("VALID:", summary["valid"])

result = calculate_gas_pressure(custom_gas, mass_kg=2.0, volume_m3=0.5, temperature_k=300.0)
print(f"PRESSURE: {result.pressure_bar_absolute:.4f} bar(a)")
print("CALCULATION TRACE:")
for line in result.calculation_trace:
    print("-", line)
