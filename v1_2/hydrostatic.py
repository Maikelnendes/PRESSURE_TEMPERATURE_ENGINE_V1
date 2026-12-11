"""Hydrostatic pressure calculations for a static, uniform-density liquid."""
GRAVITY_M_S2 = 9.80665

def hydrostatic_pressure(rho_kg_m3: float, height_m: float, gravity_m_s2: float = GRAVITY_M_S2) -> float:
    """Return pressure increment rho*g*h in Pa."""
    if rho_kg_m3 <= 0 or height_m < 0 or gravity_m_s2 <= 0:
        raise ValueError("Density and gravity must be > 0; height must be >= 0.")
    return rho_kg_m3 * gravity_m_s2 * height_m

def hydrostatic_absolute_pressure(surface_pressure_abs_pa: float, rho_kg_m3: float,
                                  height_m: float, gravity_m_s2: float = GRAVITY_M_S2) -> float:
    if surface_pressure_abs_pa < 0:
        raise ValueError("Surface absolute pressure must be >= 0 Pa.")
    return surface_pressure_abs_pa + hydrostatic_pressure(rho_kg_m3, height_m, gravity_m_s2)
