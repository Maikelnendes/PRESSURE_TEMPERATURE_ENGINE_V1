"""Unified V1.2 pressure calculation facade."""
from .pressure_units import convert_pressure, gauge_to_absolute, absolute_to_gauge
from .hydrostatic import hydrostatic_pressure, hydrostatic_absolute_pressure
from .darcy_weisbach import calculate_darcy_weisbach
from .hazen_williams import calculate_hazen_williams

def ideal_gas_pressure(mass_kg: float, gas_constant_j_kg_k: float, temperature_k: float,
                       volume_m3: float) -> float:
    if mass_kg < 0 or gas_constant_j_kg_k <= 0 or temperature_k <= 0 or volume_m3 <= 0:
        raise ValueError("Mass must be >= 0; R, temperature and volume must be > 0.")
    return mass_kg * gas_constant_j_kg_k * temperature_k / volume_m3

def real_gas_pressure(mass_kg: float, compressibility_z: float, gas_constant_j_kg_k: float,
                      temperature_k: float, volume_m3: float) -> float:
    if compressibility_z <= 0:
        raise ValueError("Compressibility factor Z must be > 0.")
    return ideal_gas_pressure(mass_kg, gas_constant_j_kg_k, temperature_k, volume_m3) * compressibility_z

__all__ = [
    "convert_pressure", "gauge_to_absolute", "absolute_to_gauge",
    "hydrostatic_pressure", "hydrostatic_absolute_pressure",
    "calculate_darcy_weisbach", "calculate_hazen_williams",
    "ideal_gas_pressure", "real_gas_pressure",
]
