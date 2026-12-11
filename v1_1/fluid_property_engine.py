"""Fluid property handling and basic state calculations for V1.1."""
from dataclasses import dataclass
from math import isfinite
from .fluid_models import FluidProperties
from .fluid_validation import validate_fluid_properties

@dataclass(frozen=True)
class FluidPressureResult:
    pressure_absolute_pa: float
    pressure_kpa: float
    pressure_bar_absolute: float
    equation: str
    calculation_trace: tuple[str, ...]

def validate_and_summarize(fluid: FluidProperties) -> dict:
    result = validate_fluid_properties(fluid)
    return {
        "fluid_name": fluid.name,
        "model": fluid.model,
        "valid": result.valid,
        "checked_fields": result.checked_fields,
        "issues": result.issues,
        "property_summary": {
            "density_kg_m3": fluid.density_kg_m3,
            "specific_heat_j_kg_k": fluid.specific_heat_j_kg_k,
            "specific_gas_constant_j_kg_k": fluid.specific_gas_constant_j_kg_k,
            "compressibility_factor_z": (
                1.0 if fluid.model == "ideal_gas" else fluid.compressibility_factor_z
            ),
            "bulk_modulus_pa": fluid.bulk_modulus_pa,
            "reference_temperature_k": fluid.reference_temperature_k,
            "reference_pressure_pa": fluid.reference_pressure_pa,
        },
    }

def calculate_gas_pressure(fluid: FluidProperties, mass_kg: float,
                           volume_m3: float, temperature_k: float) -> FluidPressureResult:
    """Calculate absolute gas pressure using P_abs*V = m*Z*R_specific*T.

    Ideal gas uses Z=1. Real gas uses the user-supplied Z. This is a
    simplified EOS application; Z must be validated for the intended state.
    """
    validation = validate_fluid_properties(fluid)
    if not validation.valid:
        details = "; ".join(f"{i.field}: {i.message}" for i in validation.issues if i.severity == "ERROR")
        raise ValueError(f"Fluid properties are invalid: {details}")
    if fluid.model not in {"ideal_gas", "real_gas"}:
        raise ValueError("calculate_gas_pressure supports ideal_gas or real_gas only.")
    for field, value in (("mass_kg", mass_kg), ("volume_m3", volume_m3), ("temperature_k", temperature_k)):
        if not isinstance(value, (int, float)) or not isfinite(value) or value <= 0:
            raise ValueError(f"{field} must be a finite number greater than zero.")

    z = 1.0 if fluid.model == "ideal_gas" else float(fluid.compressibility_factor_z)
    r = float(fluid.specific_gas_constant_j_kg_k)
    p = mass_kg * z * r * temperature_k / volume_m3
    equation = "P_abs = m * Z * R_specific * T / V"
    trace = (
        f"Model: {fluid.model}",
        f"Z = {z:.6g}",
        f"m = {mass_kg:.6g} kg",
        f"R_specific = {r:.6g} J/(kg K)",
        f"T = {temperature_k:.6g} K",
        f"V = {volume_m3:.6g} m3",
        f"P_abs = ({mass_kg:.6g} * {z:.6g} * {r:.6g} * {temperature_k:.6g}) / {volume_m3:.6g}",
        f"P_abs = {p:.6g} Pa",
    )
    return FluidPressureResult(p, p / 1000.0, p / 100000.0, equation, trace)
