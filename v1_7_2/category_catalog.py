"""Top-level calculation categories for the V1.7.2 GUI.

Only methods already present in the V1.7 calculation registry are exposed as
runnable. Categories without a complete, reviewed GUI workflow are explicitly
marked as planned instead of being represented by placeholder calculations.
"""
from dataclasses import dataclass

@dataclass(frozen=True)
class CategoryDefinition:
    key: str
    label: str
    description: str
    calculation_keys: tuple[str, ...]
    availability_note: str = ""

CATEGORIES = (
    CategoryDefinition(
        "pressure", "Pressure Calculation",
        "Calculate gas pressure, hydrostatic pressure, or convert pressure basis.",
        ("ideal_gas_pressure", "hydrostatic_pressure", "gauge_to_absolute"),
    ),
    CategoryDefinition(
        "temperature", "Temperature Calculation",
        "Calculate ideal-gas temperature, sensible heat, heat-transfer rate, thermal balance, or transient temperature.",
        ("temperature_from_pressure", "sensible_heat", "heat_transfer_rate", "thermal_energy_balance", "lumped_transient"),
    ),
    CategoryDefinition(
        "flow", "Fluid Flow Calculation",
        "Calculate pressure loss for supported steady, single-phase, full-pipe flow models.",
        ("darcy_weisbach", "hazen_williams"),
    ),
    CategoryDefinition(
        "thermodynamic", "Thermodynamic Analysis",
        "Thermodynamic property and state analysis.",
        (),
        "No interactive thermodynamic state solver is enabled yet. Steam/water property support requires an IAPWS-IF97 backend; real-gas calculations require a validated equation of state and property source.",
    ),
    CategoryDefinition(
        "safety", "Safety Limit Analysis",
        "Compare process conditions with explicitly supplied operating or design limits.",
        (),
        "The V1.4 pressure-temperature screening engine exists, but a dedicated GUI input form and reviewed limit/basis workflow are not yet connected. This category is reserved; no safety verdict is generated here.",
    ),
)


def list_categories():
    return CATEGORIES


def get_category(key: str) -> CategoryDefinition:
    for item in CATEGORIES:
        if item.key == key:
            return item
    raise KeyError(f"Unknown calculation category: {key}")
