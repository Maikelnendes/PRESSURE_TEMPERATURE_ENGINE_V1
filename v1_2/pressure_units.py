"""Pressure unit conversions and gauge/absolute pressure helpers."""
from dataclasses import dataclass

PA_PER_BAR = 100_000.0
PA_PER_KPA = 1_000.0
PA_PER_MPA = 1_000_000.0
PA_PER_PSI = 6_894.757293168
PA_PER_MMHG = 133.322387415

_TO_PA = {
    "Pa": 1.0, "kPa": PA_PER_KPA, "bar": PA_PER_BAR,
    "MPa": PA_PER_MPA, "psi": PA_PER_PSI, "mmHg": PA_PER_MMHG,
}

def convert_pressure(value: float, from_unit: str, to_unit: str) -> float:
    """Convert pressure units. Units are case-sensitive."""
    if from_unit not in _TO_PA or to_unit not in _TO_PA:
        raise ValueError(f"Unsupported pressure unit: {from_unit!r} or {to_unit!r}")
    return float(value) * _TO_PA[from_unit] / _TO_PA[to_unit]

def gauge_to_absolute(gauge_pressure_pa: float, atmospheric_pressure_pa: float = 101325.0) -> float:
    if atmospheric_pressure_pa <= 0:
        raise ValueError("Atmospheric pressure must be > 0 Pa.")
    result = float(gauge_pressure_pa) + float(atmospheric_pressure_pa)
    if result < 0:
        raise ValueError("Absolute pressure cannot be negative.")
    return result

def absolute_to_gauge(absolute_pressure_pa: float, atmospheric_pressure_pa: float = 101325.0) -> float:
    if absolute_pressure_pa < 0 or atmospheric_pressure_pa <= 0:
        raise ValueError("Absolute pressure must be >= 0 Pa and atmospheric pressure > 0 Pa.")
    return float(absolute_pressure_pa) - float(atmospheric_pressure_pa)
