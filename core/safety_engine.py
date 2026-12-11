"""Screening-level operating-limit checks; not a certified protection system."""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class LimitCheck:
    parameter: str
    value: float
    design_limit: float
    utilization: float
    status: str
    message: str

def check_upper_limit(parameter: str, value: float, design_limit: float,
                      warning_fraction: float = 0.90) -> LimitCheck:
    if not isfinite(value) or not isfinite(design_limit):
        raise ValueError("Value and design limit must be finite.")
    if design_limit <= 0:
        raise ValueError("Design limit must be greater than zero.")
    if not 0 < warning_fraction < 1:
        raise ValueError("warning_fraction must be between zero and one.")
    ratio = value / design_limit
    if value > design_limit:
        status, message = "EXCEEDED", f"{parameter} exceeds the entered design limit."
    elif ratio >= warning_fraction:
        status, message = "WARNING", f"{parameter} is approaching the entered design limit."
    else:
        status, message = "NORMAL", f"{parameter} is below the entered warning threshold."
    return LimitCheck(parameter, value, design_limit, ratio, status, message)

def assess_pressure_temperature(pressure_pa: float, pressure_design_pa: float,
                                temperature_k: float, temperature_design_k: float,
                                warning_fraction: float = 0.90) -> dict:
    """Pressure values must use the same basis (absolute or gauge); temperature in K."""
    return {
        "pressure": check_upper_limit("Pressure", pressure_pa, pressure_design_pa, warning_fraction),
        "temperature": check_upper_limit("Temperature", temperature_k, temperature_design_k, warning_fraction),
    }
