"""Validation rules for user-supplied fluid properties.

This module validates input consistency and physical positivity. It does not
certify that user-entered properties are accurate for a particular state.
"""
from math import isfinite
from .fluid_models import FluidProperties, FluidValidationResult, ValidationIssue

SUPPORTED_MODELS = {"ideal_gas", "real_gas", "incompressible_liquid"}

def validate_fluid_properties(fluid: FluidProperties) -> FluidValidationResult:
    issues: list[ValidationIssue] = []
    checked: list[str] = []

    def required_positive(field: str, value: float | None) -> None:
        checked.append(field)
        if value is None or not isinstance(value, (int, float)) or not isfinite(value) or value <= 0:
            issues.append(ValidationIssue("ERROR", field, f"{field} must be a finite number greater than zero."))

    checked.append("name")
    if not isinstance(fluid.name, str) or not fluid.name.strip():
        issues.append(ValidationIssue("ERROR", "name", "Fluid name is required."))

    checked.append("model")
    if fluid.model not in SUPPORTED_MODELS:
        issues.append(ValidationIssue("ERROR", "model", f"Unsupported model. Choose one of: {', '.join(sorted(SUPPORTED_MODELS))}."))

    required_positive("density_kg_m3", fluid.density_kg_m3)
    required_positive("specific_heat_j_kg_k", fluid.specific_heat_j_kg_k)
    required_positive("reference_temperature_k", fluid.reference_temperature_k)
    required_positive("reference_pressure_pa", fluid.reference_pressure_pa)

    if fluid.model in {"ideal_gas", "real_gas"}:
        required_positive("specific_gas_constant_j_kg_k", fluid.specific_gas_constant_j_kg_k)
        if fluid.model == "ideal_gas":
            checked.append("compressibility_factor_z")
            if fluid.compressibility_factor_z not in (None, 1, 1.0):
                issues.append(ValidationIssue("ERROR", "compressibility_factor_z", "Ideal-gas model fixes Z = 1.0."))
        else:
            required_positive("compressibility_factor_z", fluid.compressibility_factor_z)
    elif fluid.model == "incompressible_liquid":
        checked.extend(["specific_gas_constant_j_kg_k", "compressibility_factor_z"])
        if fluid.specific_gas_constant_j_kg_k is not None:
            issues.append(ValidationIssue("WARNING", "specific_gas_constant_j_kg_k", "Gas constant is not used by the incompressible-liquid model."))
        if fluid.compressibility_factor_z is not None:
            issues.append(ValidationIssue("WARNING", "compressibility_factor_z", "Compressibility factor Z is not used by the incompressible-liquid model."))
        if fluid.bulk_modulus_pa is not None:
            required_positive("bulk_modulus_pa", fluid.bulk_modulus_pa)

    return FluidValidationResult(
        valid=not any(issue.severity == "ERROR" for issue in issues),
        issues=tuple(issues),
        checked_fields=tuple(checked),
    )
