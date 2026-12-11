"""H2O properties using IAPWS-IF97. P in absolute MPa; T in K."""
from dataclasses import dataclass, asdict
import math

try:
    from iapws import IAPWS97
    IAPWS_AVAILABLE = True
except ImportError:
    IAPWS97 = None
    IAPWS_AVAILABLE = False

@dataclass
class FluidPropertyResult:
    model: str
    fluid: str
    phase: str
    pressure_mpa: float
    temperature_k: float
    density_kg_m3: float
    specific_volume_m3_kg: float
    enthalpy_kj_kg: float
    entropy_kj_kg_k: float
    cp_kj_kg_k: float | None
    cv_kj_kg_k: float | None
    viscosity_pa_s: float | None
    thermal_conductivity_w_m_k: float | None
    status: str
    source: str
    assumptions: tuple

    def to_dict(self):
        return asdict(self)

def _positive(name, value):
    try:
        x = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be numeric") from None
    if not math.isfinite(x) or x <= 0:
        raise ValueError(f"{name} must be finite and greater than zero")
    return x

def _require():
    if not IAPWS_AVAILABLE:
        raise ImportError("Install dependency with: python -m pip install iapws")

def _optional(state, attr):
    value = getattr(state, attr, None)
    try:
        return float(value) if value is not None else None
    except (TypeError, ValueError):
        return None

def _phase_pt(p, t):
    # Saturation-based phase classification where the saturation state exists.
    try:
        ts = IAPWS97(P=p, x=0).T
        if abs(t - ts) <= 1e-5:
            return "saturated"
        return "compressed_liquid" if t < ts else "superheated_vapor"
    except Exception:
        return "single_phase_or_near_critical"

def _result(state, p, t, phase):
    return FluidPropertyResult(
        model="IAPWS-IF97", fluid="Water (H2O)", phase=phase,
        pressure_mpa=p, temperature_k=t,
        density_kg_m3=float(state.rho),
        specific_volume_m3_kg=float(state.v),
        enthalpy_kj_kg=float(state.h),
        entropy_kj_kg_k=float(state.s),
        cp_kj_kg_k=_optional(state, "cp"),
        cv_kj_kg_k=_optional(state, "cv"),
        viscosity_pa_s=_optional(state, "mu"),
        thermal_conductivity_w_m_k=_optional(state, "k"),
        status="CALCULATED",
        source="IAPWS Industrial Formulation 1997 (IF97), via iapws",
        assumptions=(
            "Pure H2O in thermodynamic equilibrium",
            "Pressure is absolute MPa; temperature is K",
            "Validity is limited to the IAPWS-IF97 domain",
        ),
    )

def calculate_water_steam_pt(pressure_mpa, temperature_k):
    """Return H2O properties at P (absolute MPa), T (K)."""
    _require()
    p = _positive("pressure_mpa", pressure_mpa)
    t = _positive("temperature_k", temperature_k)
    try:
        state = IAPWS97(P=p, T=t)
    except Exception as exc:
        raise ValueError(f"IAPWS-IF97 rejected this P-T state: {exc}") from exc
    return _result(state, p, t, _phase_pt(p, t))

def calculate_saturated_state(pressure_mpa, quality):
    """Return saturated H2O properties; quality x must be between 0 and 1."""
    _require()
    p = _positive("pressure_mpa", pressure_mpa)
    try:
        x = float(quality)
    except (TypeError, ValueError):
        raise ValueError("quality must be numeric in [0, 1]") from None
    if not math.isfinite(x) or not 0 <= x <= 1:
        raise ValueError("quality must be in [0, 1]")
    try:
        state = IAPWS97(P=p, x=x)
    except Exception as exc:
        raise ValueError(f"IAPWS-IF97 saturated-state calculation failed: {exc}") from exc
    phase = "saturated_liquid" if x == 0 else "saturated_vapor" if x == 1 else "two_phase_mixture"
    return _result(state, p, float(state.T), phase)
