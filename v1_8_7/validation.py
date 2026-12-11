"""Input and result validation helpers for PRESSURE_TEMPERATURE_ENGINE V1.8.7."""

from dataclasses import asdict, is_dataclass
import math


SUPPORTED_FLUID_TYPES = {
    "water_steam_pt",
    "pure_gas_pr",
    "custom_gas_pr",
    "gas_mixture_pr",
    "water_saturation_pressure",
}


def _number(value, name):
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError(f"{name} must be a number")
    if not math.isfinite(float(value)):
        raise ValueError(f"{name} must be finite")
    return float(value)


def validate_fluid_request(request):
    """Validate common request structure and fluid-specific required fields.

    This validates input structure/ranges only; it does not certify model accuracy
    or determine thermodynamic phase stability.
    """
    if not isinstance(request, dict):
        raise TypeError("request must be a dictionary")

    kind = request.get("fluid_type")
    if kind not in SUPPORTED_FLUID_TYPES:
        raise ValueError(f"Unsupported fluid_type: {kind}")

    if kind == "water_saturation_pressure":
        p = _number(request.get("pressure_mpa"), "pressure_mpa")
        if not 0 < p < 22.064:
            raise ValueError("pressure_mpa must be between 0 and 22.064 MPa")
        return True

    p = _number(request.get("pressure_mpa"), "pressure_mpa")
    if p <= 0:
        raise ValueError("pressure_mpa must be greater than zero")

    if kind != "water_saturation_pressure":
        t = _number(request.get("temperature_k"), "temperature_k")
        if t <= 0:
            raise ValueError("temperature_k must be greater than zero")

    if kind == "custom_gas_pr" and "fluid" not in request:
        raise ValueError("fluid is required for custom_gas_pr")

    if kind == "pure_gas_pr" and "component" not in request:
        raise ValueError("component is required for pure_gas_pr")

    if kind == "gas_mixture_pr":
        components = request.get("components")
        if not isinstance(components, (list, tuple)) or not components:
            raise ValueError("components must be a non-empty list or tuple")

    return True


def _to_mapping(result):
    if isinstance(result, dict):
        return result
    if is_dataclass(result):
        return asdict(result)
    if hasattr(result, "__dict__"):
        return vars(result)
    raise TypeError("result must be a dictionary or an object with fields")


def validate_property_result(result):
    """Check that common physical output fields are present and plausible.

    Returns a structured report rather than silently modifying engine results.
    """
    data = _to_mapping(result)
    checks = []

    density = data.get("density_kg_m3")
    if density is not None:
        try:
            density = _number(density, "density_kg_m3")
            checks.append({
                "name": "density_positive",
                "passed": density > 0,
                "value": density,
            })
        except (TypeError, ValueError) as exc:
            checks.append({
                "name": "density_positive",
                "passed": False,
                "message": str(exc),
            })

    z = data.get("compressibility_factor")
    if z is None:
        z = data.get("z_factor", data.get("Z"))
    if z is not None:
        try:
            z = _number(z, "compressibility_factor")
            checks.append({
                "name": "compressibility_factor_positive",
                "passed": z > 0,
                "value": z,
            })
        except (TypeError, ValueError) as exc:
            checks.append({
                "name": "compressibility_factor_positive",
                "passed": False,
                "message": str(exc),
            })

    if not checks:
        return {
            "status": "NOT_EVALUATED",
            "passed": False,
            "checks": [],
            "message": "No recognized density or compressibility field found.",
        }

    passed = all(item["passed"] for item in checks)
    return {
        "status": "PASS" if passed else "FAIL",
        "passed": passed,
        "checks": checks,
    }
