"""Typed fluid-property models for PRESSURE_TEMPERATURE_ENGINE V1.1."""
from dataclasses import dataclass
from typing import Literal

FluidModel = Literal["ideal_gas", "real_gas", "incompressible_liquid"]

@dataclass(frozen=True)
class FluidProperties:
    name: str
    model: FluidModel
    density_kg_m3: float
    specific_heat_j_kg_k: float
    reference_temperature_k: float
    reference_pressure_pa: float
    specific_gas_constant_j_kg_k: float | None = None
    compressibility_factor_z: float | None = None
    bulk_modulus_pa: float | None = None
    source: str = "user_defined"
    notes: str = ""

@dataclass(frozen=True)
class ValidationIssue:
    severity: str
    field: str
    message: str

@dataclass(frozen=True)
class FluidValidationResult:
    valid: bool
    issues: tuple[ValidationIssue, ...]
    checked_fields: tuple[str, ...]
