"""Pressure calculations for ideal-gas, fixed-mass, rigid-volume systems.

All calculations use SI units:
  pressure: Pa (absolute unless explicitly stated)
  temperature: K
  mass: kg
  volume: m3
  specific gas constant: J/(kg K)
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class PressureResult:
    pressure_pa: float
    pressure_kpa: float
    pressure_bar: float
    pressure_gauge_pa: float | None = None

def _positive(name: str, value: float) -> None:
    if not isfinite(value) or value <= 0:
        raise ValueError(f"{name} must be a finite value greater than zero.")

def ideal_gas_pressure(mass_kg: float, specific_gas_constant_j_kg_k: float,
                       volume_m3: float, temperature_k: float,
                       atmospheric_pressure_pa: float = 101325.0) -> PressureResult:
    """Return absolute pressure from P*V = m*R*T."""
    _positive("mass_kg", mass_kg)
    _positive("specific_gas_constant_j_kg_k", specific_gas_constant_j_kg_k)
    _positive("volume_m3", volume_m3)
    _positive("temperature_k", temperature_k)
    _positive("atmospheric_pressure_pa", atmospheric_pressure_pa)
    p = mass_kg * specific_gas_constant_j_kg_k * temperature_k / volume_m3
    return PressureResult(p, p / 1000.0, p / 100000.0, p - atmospheric_pressure_pa)

def temperature_from_ideal_gas(pressure_absolute_pa: float, mass_kg: float,
                               specific_gas_constant_j_kg_k: float,
                               volume_m3: float) -> float:
    """Return temperature in K from P*V = m*R*T."""
    for name, value in (("pressure_absolute_pa", pressure_absolute_pa),
                        ("mass_kg", mass_kg),
                        ("specific_gas_constant_j_kg_k", specific_gas_constant_j_kg_k),
                        ("volume_m3", volume_m3)):
        _positive(name, value)
    return pressure_absolute_pa * volume_m3 / (mass_kg * specific_gas_constant_j_kg_k)
