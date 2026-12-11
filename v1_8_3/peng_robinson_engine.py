"""Peng-Robinson cubic equation of state for pure components.

Input units:
- Pressure: MPa absolute
- Temperature and critical temperature: K
- Critical pressure: MPa absolute
- Molar mass: kg/mol
- Acentric factor: dimensionless

Output density is kg/m3. This is a thermodynamic property model, not a
pressure-vessel/piping design code or a process-safety certification tool.
"""
from dataclasses import dataclass
import math
from typing import Tuple

R = 8.31446261815324  # J/(mol K)


@dataclass(frozen=True)
class GasComponent:
    name: str
    critical_temperature_k: float
    critical_pressure_mpa: float
    acentric_factor: float
    molar_mass_kg_mol: float


@dataclass(frozen=True)
class PengRobinsonResult:
    component: str
    pressure_mpa: float
    temperature_k: float
    phase_selection: str
    compressibility_factor: float
    compressibility_roots: Tuple[float, ...]
    density_kg_m3: float
    molar_volume_m3_mol: float
    reduced_temperature: float
    reduced_pressure: float
    acentric_factor: float
    alpha: float
    parameter_A: float
    parameter_B: float
    equation_of_state: str = "Peng-Robinson (1976)"


def _finite(name, value):
    try:
        x = float(value)
    except (TypeError, ValueError):
        raise ValueError(f"{name} must be a finite number.")
    if not math.isfinite(x):
        raise ValueError(f"{name} must be a finite number.")
    return x


def _real_cubic_roots(a, b, c):
    """Solve z^3 + a*z^2 + b*z + c = 0; return sorted real roots."""
    p = b - a*a/3.0
    q = 2.0*a*a*a/27.0 - a*b/3.0 + c
    discriminant = (q/2.0)**2 + (p/3.0)**3
    scale = max(1.0, abs((q/2.0)**2), abs((p/3.0)**3))
    tol = 1e-14 * scale

    if discriminant > tol:
        sqrt_d = math.sqrt(discriminant)
        u = math.copysign(abs(-q/2.0 + sqrt_d)**(1.0/3.0), -q/2.0 + sqrt_d)
        v = math.copysign(abs(-q/2.0 - sqrt_d)**(1.0/3.0), -q/2.0 - sqrt_d)
        roots = [u + v - a/3.0]
    elif discriminant >= -tol:
        u = math.copysign(abs(-q/2.0)**(1.0/3.0), -q/2.0)
        roots = [2.0*u - a/3.0, -u - a/3.0]
    else:
        radius = 2.0 * math.sqrt(-p/3.0)
        denom = math.sqrt(-(p/3.0)**3)
        arg = max(-1.0, min(1.0, -q/(2.0*denom)))
        theta = math.acos(arg)
        roots = [
            radius * math.cos((theta + 2.0*math.pi*k)/3.0) - a/3.0
            for k in range(3)
        ]

    # Remove numerical duplicates and retain physically positive roots only.
    unique = []
    for root in sorted(roots):
        if root > 0.0 and (not unique or abs(root - unique[-1]) > 1e-9):
            unique.append(root)
    if not unique:
        raise ArithmeticError("Peng-Robinson EOS produced no positive real compressibility root.")
    return tuple(unique)


def calculate_peng_robinson(
    component: GasComponent,
    pressure_mpa: float,
    temperature_k: float,
    phase: str = "vapor",
) -> PengRobinsonResult:
    """Calculate pure-component PR-EOS properties.

    phase='vapor' selects the largest positive real Z root.
    phase='liquid' selects the smallest positive real Z root.
    phase='stable' is not inferred here; a rigorous phase-stability / fugacity
    calculation is required to establish equilibrium phase selection.
    """
    if not isinstance(component, GasComponent):
        raise TypeError("component must be a GasComponent instance.")

    p_mpa = _finite("pressure_mpa", pressure_mpa)
    t = _finite("temperature_k", temperature_k)
    tc = _finite("critical_temperature_k", component.critical_temperature_k)
    pc_mpa = _finite("critical_pressure_mpa", component.critical_pressure_mpa)
    omega = _finite("acentric_factor", component.acentric_factor)
    mw = _finite("molar_mass_kg_mol", component.molar_mass_kg_mol)

    if p_mpa <= 0:
        raise ValueError("pressure_mpa must be greater than zero (absolute pressure).")
    if t <= 0:
        raise ValueError("temperature_k must be greater than zero.")
    if tc <= 0 or pc_mpa <= 0 or mw <= 0:
        raise ValueError("Critical temperature, critical pressure, and molar mass must be positive.")
    if not -1.0 <= omega <= 2.0:
        raise ValueError("acentric_factor is outside the supported validation range [-1, 2].")
    if phase not in ("vapor", "liquid"):
        raise ValueError("phase must be 'vapor' or 'liquid'.")

    pc = pc_mpa * 1e6  # Pa
    p = p_mpa * 1e6   # Pa
    kappa = 0.37464 + 1.54226*omega - 0.26992*omega*omega
    tr = t/tc
    alpha = (1.0 + kappa*(1.0 - math.sqrt(tr)))**2
    a = 0.45724 * R*R*tc*tc/pc * alpha
    b = 0.07780 * R*tc/pc
    A = a*p/(R*R*t*t)
    B = b*p/(R*t)

    # PR cubic: Z^3 -(1-B)Z^2 +(A-3B^2-2B)Z -(AB-B^2-B^3)=0
    roots = _real_cubic_roots(
        -(1.0 - B),
        A - 3.0*B*B - 2.0*B,
        -(A*B - B*B - B**3),
    )
    z = max(roots) if phase == "vapor" else min(roots)
    if z <= B:
        raise ArithmeticError("Selected compressibility root is not physically admissible (Z <= B).")

    molar_volume = z*R*t/p
    density = mw/molar_volume
    return PengRobinsonResult(
        component=component.name,
        pressure_mpa=p_mpa,
        temperature_k=t,
        phase_selection=phase,
        compressibility_factor=z,
        compressibility_roots=roots,
        density_kg_m3=density,
        molar_volume_m3_mol=molar_volume,
        reduced_temperature=tr,
        reduced_pressure=p/pc,
        acentric_factor=omega,
        alpha=alpha,
        parameter_A=A,
        parameter_B=B,
    )
