"""Darcy-Weisbach pressure loss for steady, single-phase, incompressible pipe flow."""
import math

def reynolds_number(rho_kg_m3: float, velocity_m_s: float, diameter_m: float,
                    dynamic_viscosity_pa_s: float) -> float:
    if rho_kg_m3 <= 0 or diameter_m <= 0 or dynamic_viscosity_pa_s <= 0 or velocity_m_s < 0:
        raise ValueError("Density, diameter, viscosity must be > 0 and velocity >= 0.")
    return rho_kg_m3 * velocity_m_s * diameter_m / dynamic_viscosity_pa_s

def darcy_friction_factor(reynolds: float, relative_roughness: float) -> tuple[float, str]:
    """Darcy friction factor: laminar 64/Re; turbulent Swamee-Jain approximation."""
    if reynolds < 0 or relative_roughness < 0:
        raise ValueError("Reynolds number and relative roughness must be >= 0.")
    if reynolds == 0:
        return 0.0, "No flow: friction factor set to 0"
    if reynolds < 2300:
        return 64.0 / reynolds, "Laminar: f = 64/Re"
    if reynolds < 4000:
        raise ValueError("Transitional flow (2300 <= Re < 4000): method is uncertain; review manually.")
    if relative_roughness == 0 and reynolds <= 0:
        raise ValueError("Invalid flow condition.")
    f = 0.25 / (math.log10(relative_roughness / 3.7 + 5.74 / (reynolds ** 0.9)) ** 2)
    return f, "Turbulent: Swamee-Jain approximation"

def calculate_darcy_weisbach(rho_kg_m3: float, velocity_m_s: float, diameter_m: float,
                              length_m: float, dynamic_viscosity_pa_s: float,
                              roughness_m: float = 0.0, minor_loss_k: float = 0.0) -> dict:
    """Calculate friction + minor-loss pressure drop in Pa."""
    if rho_kg_m3 <= 0 or diameter_m <= 0 or length_m < 0 or dynamic_viscosity_pa_s <= 0:
        raise ValueError("Density, diameter and viscosity must be > 0; length >= 0.")
    if velocity_m_s < 0 or roughness_m < 0 or minor_loss_k < 0:
        raise ValueError("Velocity, roughness and minor-loss K must be >= 0.")
    re = reynolds_number(rho_kg_m3, velocity_m_s, diameter_m, dynamic_viscosity_pa_s)
    f, method = darcy_friction_factor(re, roughness_m / diameter_m)
    dynamic_pressure = rho_kg_m3 * velocity_m_s ** 2 / 2.0
    friction = f * (length_m / diameter_m) * dynamic_pressure
    minor = minor_loss_k * dynamic_pressure
    total = friction + minor
    return {
        "reynolds": re, "darcy_friction_factor": f, "friction_method": method,
        "dynamic_pressure_pa": dynamic_pressure, "friction_loss_pa": friction,
        "minor_loss_pa": minor, "total_pressure_drop_pa": total,
        "calculation_trace": [
            "Re = rho * v * D / mu",
            f"Re = {re:.6g}",
            f"Friction factor: {method}; f = {f:.6g}",
            "Dynamic pressure = rho * v^2 / 2",
            f"Friction loss = f * (L/D) * dynamic pressure = {friction:.6g} Pa",
            f"Minor loss = K * dynamic pressure = {minor:.6g} Pa",
            f"Total pressure drop = {total:.6g} Pa",
        ],
    }
