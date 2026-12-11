"""Small transparent reference equations for benchmark examples.

These equations are intentionally limited to the stated assumptions.
"""
from math import exp

def ideal_gas_pressure_pa(mass_kg, specific_gas_constant, temperature_k, volume_m3, z=1.0):
    if min(mass_kg, specific_gas_constant, temperature_k, volume_m3, z) <= 0:
        raise ValueError("All ideal/simplified gas inputs must be positive.")
    return mass_kg * z * specific_gas_constant * temperature_k / volume_m3

def hydrostatic_pressure_pa(density_kg_m3, gravity_m_s2, height_m):
    if density_kg_m3 < 0 or gravity_m_s2 <= 0 or height_m < 0:
        raise ValueError("Invalid hydrostatic input.")
    return density_kg_m3 * gravity_m_s2 * height_m

def sensible_heat_j(mass_kg, cp_j_kgk, delta_temperature_k):
    if mass_kg <= 0 or cp_j_kgk <= 0:
        raise ValueError("Mass and specific heat must be positive.")
    return mass_kg * cp_j_kgk * delta_temperature_k

def darcy_laminar_pressure_drop_pa(friction_factor, length_m, diameter_m, density_kg_m3, velocity_m_s):
    if min(friction_factor, length_m, diameter_m, density_kg_m3) <= 0:
        raise ValueError("Darcy inputs must be positive.")
    return friction_factor * (length_m / diameter_m) * (density_kg_m3 * velocity_m_s**2 / 2)

def lumped_temperature_analytical_k(initial_k, ambient_k, power_w, ua_w_k, thermal_capacity_j_k, time_s):
    if ua_w_k <= 0 or thermal_capacity_j_k <= 0 or time_s < 0:
        raise ValueError("UA and thermal capacity must be positive; time cannot be negative.")
    steady = ambient_k + power_w / ua_w_k
    return steady + (initial_k - steady) * exp(-ua_w_k * time_s / thermal_capacity_j_k)
