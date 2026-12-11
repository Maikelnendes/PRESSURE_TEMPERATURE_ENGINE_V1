"""Built-in fluid identity catalog for V1.7.1.

Gas constants are derived from molar mass using the CODATA molar gas constant.
The ideal-gas model is an approximation and is not a substitute for a real-gas EOS.
Steam properties require IAPWS-IF97 integration; liquid water properties require
state-dependent data and are deliberately not guessed in this catalog.
"""
from dataclasses import dataclass

R_UNIVERSAL_J_MOL_K = 8.31446261815324  # CODATA 2018

@dataclass(frozen=True)
class FluidDefinition:
    key: str
    label: str
    phase: str
    molar_mass_kg_mol: float | None
    model: str
    source: str
    limitation: str

    @property
    def specific_gas_constant_j_kg_k(self) -> float | None:
        if self.molar_mass_kg_mol is None:
            return None
        return R_UNIVERSAL_J_MOL_K / self.molar_mass_kg_mol

FLUIDS = (
    FluidDefinition("dry_air", "Air (Dry Air)", "gas", 0.02896546, "ideal_gas", "Molar mass reference; CODATA R", "Ideal-gas approximation; use validated real-gas properties where required."),
    FluidDefinition("nitrogen", "Nitrogen (N₂)", "gas", 0.0280134, "ideal_gas", "NIST Chemistry WebBook SRD 69; CODATA R", "Ideal-gas approximation; validate operating state."),
    FluidDefinition("oxygen", "Oxygen (O₂)", "gas", 0.0319988, "ideal_gas", "NIST Chemistry WebBook SRD 69; CODATA R", "Ideal-gas approximation; validate operating state."),
    FluidDefinition("hydrogen", "Hydrogen (H₂)", "gas", 0.00201588, "ideal_gas", "Molar-mass reference; CODATA R", "Ideal-gas approximation; validate operating state and safety requirements."),
    FluidDefinition("methane", "Methane (CH₄)", "gas", 0.016043, "ideal_gas", "NIST molecular-weight reference; CODATA R", "Ideal-gas approximation only; real-gas EOS may be necessary."),
    FluidDefinition("steam", "Steam / Water Vapor", "vapor", None, "iapws_if97_required", "IAPWS-IF97 (planned property backend)", "Not enabled for gas-law calculation until IAPWS-IF97 state-property integration."),
    FluidDefinition("water", "Water (Liquid)", "liquid", None, "liquid_property_model_required", "State-dependent water property source required", "Not valid for ideal-gas equation; liquid properties depend on state."),
    FluidDefinition("custom", "Custom Fluid", "user_defined", None, "user_defined", "User-supplied property data", "User must supply traceable properties and select a physically valid model."),
)

def get_fluid(key: str) -> FluidDefinition:
    for fluid in FLUIDS:
        if fluid.key == key:
            return fluid
    raise KeyError(f"Unknown fluid selection: {key}")

def list_fluids() -> tuple[FluidDefinition, ...]:
    return FLUIDS
