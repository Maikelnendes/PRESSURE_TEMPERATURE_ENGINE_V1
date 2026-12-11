"""UI calculation definitions mapped to verified V1.6.2 legacy adapters.

The registry contains only calculations whose adapter signatures were inspected
in the supplied V1.0-V1.6 source and V1.6.2 addon.
"""
from dataclasses import dataclass
from typing import Callable

@dataclass(frozen=True)
class InputField:
    key: str
    label: str
    unit: str
    default: float

@dataclass(frozen=True)
class CalculationDefinition:
    key: str
    label: str
    category: str
    description: str
    fields: tuple[InputField, ...]
    adapter_name: str

CALCULATIONS = (
    CalculationDefinition("ideal_gas_pressure", "Ideal Gas Pressure", "Pressure", "Fixed-mass ideal gas in a rigid volume.", (
        InputField("mass_kg", "Mass", "kg", 2.0), InputField("specific_gas_constant_j_kg_k", "Specific gas constant", "J/(kg·K)", 287.0), InputField("volume_m3", "Volume", "m³", 0.5), InputField("temperature_k", "Temperature", "K", 300.0)), "run_v10_ideal_gas_pressure"),
    CalculationDefinition("temperature_from_pressure", "Temperature from Ideal Gas", "Temperature", "Solve ideal-gas temperature from absolute pressure.", (
        InputField("pressure_absolute_pa", "Absolute pressure", "Pa(a)", 344400.0), InputField("mass_kg", "Mass", "kg", 2.0), InputField("specific_gas_constant_j_kg_k", "Specific gas constant", "J/(kg·K)", 287.0), InputField("volume_m3", "Volume", "m³", 0.5)), "run_v10_temperature_from_pressure"),
    CalculationDefinition("sensible_heat", "Sensible Heat", "Temperature", "Heat required for a specified temperature change.", (
        InputField("mass_kg", "Mass", "kg", 2.0), InputField("specific_heat_j_kg_k", "Specific heat", "J/(kg·K)", 4180.0), InputField("initial_temperature_k", "Initial temperature", "K", 300.0), InputField("final_temperature_k", "Final temperature", "K", 310.0)), "run_v13_sensible_heat"),
    CalculationDefinition("heat_transfer_rate", "Heat Transfer Rate", "Temperature", "Heat-transfer rate using supplied overall coefficient and temperature difference.", (
        InputField("heat_transfer_coefficient_w_m2_k", "Overall heat-transfer coefficient", "W/(m²·K)", 250.0), InputField("area_m2", "Area", "m²", 2.0), InputField("temperature_difference_k", "Temperature difference", "K", 30.0)), "run_v13_heat_transfer"),
    CalculationDefinition("thermal_energy_balance", "Thermal Energy Balance", "Temperature", "Lumped thermal mass with constant heat input and heat loss.", (
        InputField("mass_kg", "Mass", "kg", 2.0), InputField("specific_heat_j_kg_k", "Specific heat", "J/(kg·K)", 4180.0), InputField("initial_temperature_k", "Initial temperature", "K", 300.0), InputField("heat_input_w", "Heat input", "W", 5000.0), InputField("heat_loss_w", "Heat loss", "W", 1000.0), InputField("duration_s", "Duration", "s", 60.0)), "run_v13_thermal_energy_balance"),
    CalculationDefinition("hydrostatic_pressure", "Hydrostatic Pressure", "Pressure", "Static liquid with uniform density and constant gravity.", (
        InputField("rho_kg_m3", "Fluid density", "kg/m³", 1000.0), InputField("height_m", "Liquid height", "m", 10.0), InputField("gravity_m_s2", "Gravity", "m/s²", 9.80665)), "run_v12_hydrostatic"),
    CalculationDefinition("darcy_weisbach", "Darcy-Weisbach Pressure Drop", "Pressure Drop", "Steady single-phase incompressible flow; transitional Reynolds range is rejected by the engine.", (
        InputField("rho_kg_m3", "Fluid density", "kg/m³", 998.2), InputField("velocity_m_s", "Velocity", "m/s", 2.0), InputField("diameter_m", "Pipe internal diameter", "m", 0.1), InputField("length_m", "Pipe length", "m", 100.0), InputField("dynamic_viscosity_pa_s", "Dynamic viscosity", "Pa·s", 0.001), InputField("roughness_m", "Absolute roughness", "m", 0.000045), InputField("minor_loss_k", "Minor-loss coefficient K", "dimensionless", 1.0)), "run_v12_darcy_weisbach"),
    CalculationDefinition("hazen_williams", "Hazen-Williams Pressure Drop", "Pressure Drop", "Empirical water equation for full, pressurized pipes only.", (
        InputField("flow_m3_s", "Flow rate", "m³/s", 0.01), InputField("diameter_m", "Pipe internal diameter", "m", 0.1), InputField("length_m", "Pipe length", "m", 100.0), InputField("c_factor", "Hazen-Williams C", "dimensionless", 130.0)), "run_v12_hazen_williams"),
    CalculationDefinition("lumped_transient", "Lumped Thermal Transient", "Transient Temperature", "Analytical lumped-capacitance response with constant parameters.", (
        InputField("initial_temperature_k", "Initial temperature", "K", 350.0), InputField("ambient_temperature_k", "Ambient temperature", "K", 300.0), InputField("ua_w_k", "UA", "W/K", 100.0), InputField("thermal_capacitance_j_k", "Thermal capacitance", "J/K", 10000.0), InputField("duration_s", "Duration", "s", 60.0), InputField("heat_input_w", "Heat input", "W", 0.0)), "run_v13_lumped_transient"),
    CalculationDefinition("gauge_to_absolute", "Gauge to Absolute Pressure", "Pressure Basis", "Adds atmospheric pressure to gauge pressure.", (
        InputField("gauge_pressure_pa", "Gauge pressure", "Pa(g)", 200000.0), InputField("atmospheric_pressure_pa", "Atmospheric pressure", "Pa", 101325.0)), "run_v12_gauge_to_absolute"),
)


def get_calculation(key: str) -> CalculationDefinition:
    for item in CALCULATIONS:
        if item.key == key:
            return item
    raise KeyError(f"Unknown calculation: {key}")


def execute_calculation(key: str, values: dict):
    """Dispatch to the V1.6.2 adapter; adapter invokes original engine."""
    from v1_6_2 import legacy_adapters
    definition = get_calculation(key)
    adapter: Callable = getattr(legacy_adapters, definition.adapter_name)
    expected = {field.key for field in definition.fields}
    missing = expected.difference(values)
    if missing:
        raise ValueError(f"Missing inputs: {', '.join(sorted(missing))}")
    kwargs = {field.key: float(values[field.key]) for field in definition.fields}
    return adapter(**kwargs)
