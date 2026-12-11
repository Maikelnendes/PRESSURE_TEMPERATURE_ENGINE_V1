"""Basic thermodynamic state helpers for user-supplied fluid properties."""
from dataclasses import dataclass

@dataclass(frozen=True)
class FluidProperties:
    name: str
    model: str
    specific_heat_j_kg_k: float
    specific_gas_constant_j_kg_k: float | None = None
    notes: str = ""

    def validate(self) -> None:
        if not self.name.strip():
            raise ValueError("Fluid name is required.")
        if self.model not in {"ideal_gas", "lumped_thermal"}:
            raise ValueError("model must be 'ideal_gas' or 'lumped_thermal'.")
        if self.specific_heat_j_kg_k <= 0:
            raise ValueError("Specific heat must be greater than zero.")
        if self.model == "ideal_gas":
            if self.specific_gas_constant_j_kg_k is None or self.specific_gas_constant_j_kg_k <= 0:
                raise ValueError("Ideal-gas model requires a positive specific gas constant.")
