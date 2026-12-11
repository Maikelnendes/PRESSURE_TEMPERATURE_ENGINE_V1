"""Combined pressure-temperature process state analysis.

This module is a screening/integration layer. It does not certify process safety.
All pressure inputs and pressure limits must use the same declared basis:
"absolute" or "gauge". Gauge values are converted using the supplied atmospheric
pressure before comparisons are made.
"""
from dataclasses import dataclass
from math import isfinite
from typing import Dict, List

@dataclass(frozen=True)
class ProcessAnalysisInput:
    pressure: float
    temperature: float
    pressure_min: float
    pressure_max: float
    temperature_min: float
    temperature_max: float
    pressure_basis: str = "absolute"
    atmospheric_pressure_pa: float = 101325.0
    process_id: str = "PROCESS-01"

@dataclass(frozen=True)
class ProcessAnalysisResult:
    process_id: str
    pressure_abs_pa: float
    pressure_status: str
    temperature_status: str
    combined_status: str
    within_pressure_limits: bool
    within_temperature_limits: bool
    within_all_limits: bool
    calculation_trace: List[str]

def _require_finite(name: str, value: float) -> None:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} must be a finite number.")

def _to_absolute_pa(value: float, basis: str, atmospheric_pressure_pa: float) -> float:
    value_pa = float(value) * 1_000_000.0  # pressure values are supplied in MPa
    if basis == "absolute":
        return value_pa
    return value_pa + atmospheric_pressure_pa

def analyze_process_state(data: ProcessAnalysisInput) -> ProcessAnalysisResult:
    """Evaluate measured P/T against user-provided limits.

    Pressure units: MPa (all pressure values and limits).
    Temperature units: K (all temperature values and limits).
    """
    numeric_fields = {
        "pressure": data.pressure,
        "temperature": data.temperature,
        "pressure_min": data.pressure_min,
        "pressure_max": data.pressure_max,
        "temperature_min": data.temperature_min,
        "temperature_max": data.temperature_max,
        "atmospheric_pressure_pa": data.atmospheric_pressure_pa,
    }
    for name, value in numeric_fields.items():
        _require_finite(name, value)

    if data.pressure_basis not in ("absolute", "gauge"):
        raise ValueError("pressure_basis must be 'absolute' or 'gauge'.")
    if data.pressure_min >= data.pressure_max:
        raise ValueError("pressure_min must be lower than pressure_max.")
    if data.temperature_min >= data.temperature_max:
        raise ValueError("temperature_min must be lower than temperature_max.")
    if data.atmospheric_pressure_pa <= 0:
        raise ValueError("atmospheric_pressure_pa must be greater than zero.")

    p_abs = _to_absolute_pa(data.pressure, data.pressure_basis, data.atmospheric_pressure_pa)
    p_min_abs = _to_absolute_pa(data.pressure_min, data.pressure_basis, data.atmospheric_pressure_pa)
    p_max_abs = _to_absolute_pa(data.pressure_max, data.pressure_basis, data.atmospheric_pressure_pa)

    if p_abs < 0 or p_min_abs < 0:
        raise ValueError("Absolute pressure cannot be negative.")
    if p_abs < p_min_abs:
        p_status = "PRESSURE_LOW"
    elif p_abs > p_max_abs:
        p_status = "PRESSURE_HIGH"
    else:
        p_status = "NORMAL"

    if data.temperature < data.temperature_min:
        t_status = "TEMPERATURE_LOW"
    elif data.temperature > data.temperature_max:
        t_status = "TEMPERATURE_HIGH"
    else:
        t_status = "NORMAL"

    p_ok = p_status == "NORMAL"
    t_ok = t_status == "NORMAL"
    if p_ok and t_ok:
        combined = "NORMAL"
    elif not p_ok and not t_ok:
        combined = "PRESSURE_AND_TEMPERATURE_LIMIT_EXCEEDED"
    elif not p_ok:
        combined = "PRESSURE_LIMIT_EXCEEDED"
    else:
        combined = "TEMPERATURE_LIMIT_EXCEEDED"

    trace = [
        f"Process ID: {data.process_id}",
        f"Input pressure: {data.pressure:.6g} MPa({data.pressure_basis})",
        f"Pressure basis conversion: P_abs = P_gauge + P_atm (if gauge)",
        f"Atmospheric pressure: {data.atmospheric_pressure_pa:.6g} Pa",
        f"Measured absolute pressure: {p_abs:.6g} Pa",
        f"Pressure limits: {p_min_abs:.6g} Pa to {p_max_abs:.6g} Pa (absolute equivalent)",
        f"Pressure status: {p_status}",
        f"Temperature: {data.temperature:.6g} K",
        f"Temperature limits: {data.temperature_min:.6g} K to {data.temperature_max:.6g} K",
        f"Temperature status: {t_status}",
        f"Combined screening status: {combined}",
        "Boundary rule: values exactly at a limit are treated as within limits.",
    ]
    return ProcessAnalysisResult(
        process_id=data.process_id,
        pressure_abs_pa=p_abs,
        pressure_status=p_status,
        temperature_status=t_status,
        combined_status=combined,
        within_pressure_limits=p_ok,
        within_temperature_limits=t_ok,
        within_all_limits=p_ok and t_ok,
        calculation_trace=trace,
    )
