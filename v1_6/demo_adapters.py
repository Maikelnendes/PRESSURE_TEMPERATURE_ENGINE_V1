"""Transparent demonstration adapters; not wrappers for earlier project APIs."""
from .integrated_engine import CalculationOutput

def ideal_gas_pressure_adapter(payload):
    mass = float(payload["mass_kg"])
    gas_constant = float(payload["specific_gas_constant_j_kgk"])
    temperature = float(payload["temperature_k"])
    volume = float(payload["volume_m3"])
    z = float(payload.get("compressibility_z", 1.0))
    if min(mass, gas_constant, temperature, volume, z) <= 0:
        raise ValueError("Gas inputs must be positive.")
    pressure = mass * z * gas_constant * temperature / volume
    return CalculationOutput(
        pressure, "Pa",
        [f"P = m Z R T / V", f"P = {mass:g} * {z:g} * {gas_constant:g} * {temperature:g} / {volume:g}"]
    )

def sensible_heat_adapter(payload):
    mass = float(payload["mass_kg"])
    cp = float(payload["specific_heat_j_kgk"])
    delta_t = float(payload["delta_temperature_k"])
    if mass <= 0 or cp <= 0:
        raise ValueError("Mass and specific heat must be positive.")
    heat = mass * cp * delta_t
    return CalculationOutput(
        heat, "J",
        [f"Q = m cp ΔT", f"Q = {mass:g} * {cp:g} * {delta_t:g}"]
    )
