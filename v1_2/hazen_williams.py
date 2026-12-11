"""Hazen-Williams water-pipe head-loss calculation in SI units."""
def calculate_hazen_williams(flow_m3_s: float, diameter_m: float, length_m: float,
                             c_factor: float = 130.0, water_density_kg_m3: float = 998.2,
                             gravity_m_s2: float = 9.80665) -> dict:
    """
    SI form: hf = 10.67 * L * Q^1.852 / (C^1.852 * d^4.8704)
    Returns head loss (m) and equivalent pressure drop (Pa).
    Empirical method intended for water in full, pressurized pipes.
    """
    if flow_m3_s < 0 or diameter_m <= 0 or length_m < 0 or c_factor <= 0:
        raise ValueError("Flow and length must be >= 0; diameter and C must be > 0.")
    if water_density_kg_m3 <= 0 or gravity_m_s2 <= 0:
        raise ValueError("Water density and gravity must be > 0.")
    if flow_m3_s == 0 or length_m == 0:
        hf = 0.0
    else:
        hf = 10.67 * length_m * (flow_m3_s ** 1.852) / (
            (c_factor ** 1.852) * (diameter_m ** 4.8704)
        )
    dp = water_density_kg_m3 * gravity_m_s2 * hf
    velocity = flow_m3_s / (3.141592653589793 * diameter_m ** 2 / 4.0)
    return {
        "head_loss_m": hf, "velocity_m_s": velocity,
        "pressure_drop_pa": dp,
        "calculation_trace": [
            "Hazen-Williams SI: hf = 10.67 * L * Q^1.852 / (C^1.852 * d^4.8704)",
            f"hf = {hf:.6g} m",
            f"DeltaP = rho * g * hf = {dp:.6g} Pa",
        ],
        "limitation": "Empirical approximation for water in full, pressurized pipes; not a general gas/steam or arbitrary-fluid method.",
    }
