"""Lumped thermal energy calculations. SI units throughout."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class TemperatureStepResult:
    initial_temperature_k: float
    final_temperature_k: float
    temperature_change_k: float
    net_heat_j: float

def sensible_heat(mass_kg: float, specific_heat_j_kg_k: float,
                  temperature_change_k: float) -> float:
    """Q = m * cp * delta_T (J)."""
    if not isfinite(mass_kg) or mass_kg <= 0:
        raise ValueError("mass_kg must be greater than zero.")
    if not isfinite(specific_heat_j_kg_k) or specific_heat_j_kg_k <= 0:
        raise ValueError("specific_heat_j_kg_k must be greater than zero.")
    if not isfinite(temperature_change_k):
        raise ValueError("temperature_change_k must be finite.")
    return mass_kg * specific_heat_j_kg_k * temperature_change_k

def temperature_after_heat(mass_kg: float, specific_heat_j_kg_k: float,
                           initial_temperature_k: float, net_heat_j: float) -> TemperatureStepResult:
    """Adiabatic lumped-body temperature response: delta_T = Q/(m*cp)."""
    if not isfinite(mass_kg) or mass_kg <= 0:
        raise ValueError("mass_kg must be greater than zero.")
    if not isfinite(specific_heat_j_kg_k) or specific_heat_j_kg_k <= 0:
        raise ValueError("specific_heat_j_kg_k must be greater than zero.")
    if not isfinite(initial_temperature_k) or initial_temperature_k <= 0:
        raise ValueError("initial_temperature_k must be greater than zero (Kelvin).")
    if not isfinite(net_heat_j):
        raise ValueError("net_heat_j must be finite.")
    delta_t = net_heat_j / (mass_kg * specific_heat_j_kg_k)
    final_t = initial_temperature_k + delta_t
    if final_t <= 0:
        raise ValueError("Calculated final temperature is at or below absolute zero.")
    return TemperatureStepResult(initial_temperature_k, final_t, delta_t, net_heat_j)

def transient_temperature_step(mass_kg: float, specific_heat_j_kg_k: float,
                               temperature_k: float, heat_input_w: float,
                               heat_loss_w: float, time_step_s: float) -> TemperatureStepResult:
    """Explicit Euler step for a lumped thermal mass: m*cp*dT/dt = Qin - Qloss."""
    if not isfinite(time_step_s) or time_step_s <= 0:
        raise ValueError("time_step_s must be greater than zero.")
    if not isfinite(heat_input_w) or not isfinite(heat_loss_w):
        raise ValueError("Heat rates must be finite.")
    return temperature_after_heat(
        mass_kg, specific_heat_j_kg_k, temperature_k,
        (heat_input_w - heat_loss_w) * time_step_s
    )
