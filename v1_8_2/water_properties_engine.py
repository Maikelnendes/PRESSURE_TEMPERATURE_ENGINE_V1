"""Water/steam property enhancement using IAPWS-IF97 via the iapws package.

Units: pressure MPa (absolute), temperature K, enthalpy kJ/kg,
entropy and heat capacities kJ/(kg K), density kg/m3.
This module provides thermodynamic properties only; it is not a vessel,
piping, relief-device, or process-safety design code.
"""
from dataclasses import dataclass
from typing import Optional

try:
    from iapws import IAPWS97
except ImportError as exc:  # pragma: no cover - environment dependent
    raise ImportError(
        "Package 'iapws' is required. Install with: python -m pip install iapws"
    ) from exc

P_TRIPLE_MPA = 0.000611657
P_CRITICAL_MPA = 22.064
T_TRIPLE_K = 273.16
T_CRITICAL_K = 647.096


@dataclass(frozen=True)
class WaterSteamResult:
    pressure_mpa: float
    temperature_k: float
    phase: str
    quality: Optional[float]
    density_kg_m3: float
    specific_volume_m3_kg: float
    enthalpy_kj_kg: float
    entropy_kj_kg_k: float
    cp_kj_kg_k: Optional[float]
    cv_kj_kg_k: Optional[float]
    viscosity_pa_s: Optional[float]
    thermal_conductivity_w_m_k: Optional[float]
    source: str = "IAPWS Industrial Formulation 1997 (IF97), via iapws"


def _finite_number(name: str, value: float) -> float:
    try:
        number = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a finite number.")
    if not (number == number and abs(number) != float("inf")):
        raise ValueError(f"{name} must be a finite number.")
    return number


def _optional_float(state, attr: str):
    value = getattr(state, attr, None)
    return float(value) if value is not None else None


def _to_result(state, phase: str, quality=None) -> WaterSteamResult:
    return WaterSteamResult(
        pressure_mpa=float(state.P),
        temperature_k=float(state.T),
        phase=phase,
        quality=None if quality is None else float(quality),
        density_kg_m3=float(state.rho),
        specific_volume_m3_kg=float(state.v),
        enthalpy_kj_kg=float(state.h),
        entropy_kj_kg_k=float(state.s),
        cp_kj_kg_k=_optional_float(state, "cp"),
        cv_kj_kg_k=_optional_float(state, "cv"),
        viscosity_pa_s=_optional_float(state, "mu"),
        thermal_conductivity_w_m_k=_optional_float(state, "k"),
    )


def _validate_pressure(pressure_mpa: float, below_critical: bool = False) -> float:
    p = _finite_number("pressure_mpa", pressure_mpa)
    upper_ok = p < P_CRITICAL_MPA if below_critical else p <= 100.0
    if p < P_TRIPLE_MPA or not upper_ok:
        upper = "below the critical pressure (22.064 MPa)" if below_critical else "at most 100 MPa"
        raise ValueError(f"pressure_mpa must be >= {P_TRIPLE_MPA} MPa and {upper}.")
    return p


def calculate_saturation_by_pressure(pressure_mpa: float) -> dict:
    """Return saturated liquid (x=0) and saturated vapor (x=1) at pressure."""
    p = _validate_pressure(pressure_mpa, below_critical=True)
    liquid = IAPWS97(P=p, x=0)
    vapor = IAPWS97(P=p, x=1)
    return {
        "pressure_mpa": p,
        "saturation_temperature_k": float(liquid.T),
        "saturated_liquid": _to_result(liquid, "saturated_liquid", 0.0),
        "saturated_vapor": _to_result(vapor, "saturated_vapor", 1.0),
    }


def calculate_saturation_by_temperature(temperature_k: float) -> dict:
    """Return saturated liquid and vapor at a saturation temperature."""
    t = _finite_number("temperature_k", temperature_k)
    if not (T_TRIPLE_K <= t < T_CRITICAL_K):
        raise ValueError(
            f"temperature_k must be >= {T_TRIPLE_K} K and < {T_CRITICAL_K} K."
        )
    liquid = IAPWS97(T=t, x=0)
    vapor = IAPWS97(T=t, x=1)
    return {
        "temperature_k": t,
        "saturation_pressure_mpa": float(liquid.P),
        "saturated_liquid": _to_result(liquid, "saturated_liquid", 0.0),
        "saturated_vapor": _to_result(vapor, "saturated_vapor", 1.0),
    }


def calculate_mixture_by_quality(pressure_mpa: float, quality: float) -> WaterSteamResult:
    """Calculate equilibrium two-phase water/steam properties at P and quality x."""
    p = _validate_pressure(pressure_mpa, below_critical=True)
    x = _finite_number("quality", quality)
    if not 0.0 <= x <= 1.0:
        raise ValueError("quality must be between 0 and 1.")
    state = IAPWS97(P=p, x=x)
    phase = "saturated_liquid" if x == 0 else "saturated_vapor" if x == 1 else "two_phase"
    return _to_result(state, phase, x)


def calculate_quality_from_enthalpy(pressure_mpa: float, enthalpy_kj_kg: float) -> float:
    """Calculate x from h at a pressure, only when h lies in the two-phase region."""
    p = _validate_pressure(pressure_mpa, below_critical=True)
    h = _finite_number("enthalpy_kj_kg", enthalpy_kj_kg)
    hf = float(IAPWS97(P=p, x=0).h)
    hg = float(IAPWS97(P=p, x=1).h)
    if hg <= hf:
        raise ValueError("Steam quality is undefined at or near the critical point.")
    tolerance = 1e-9
    if h < hf - tolerance or h > hg + tolerance:
        raise ValueError(
            f"Enthalpy is outside the saturation mixture range ({hf:.6f} to {hg:.6f} kJ/kg)."
        )
    return min(1.0, max(0.0, (h - hf) / (hg - hf)))
