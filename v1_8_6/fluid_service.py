
from dataclasses import asdict, is_dataclass


def _normalize_result(result):
    """Convert engine results into a consistent dictionary format."""
    if isinstance(result, dict):
        return result

    if is_dataclass(result):
        return asdict(result)

    if hasattr(result, "__dict__"):
        return vars(result)

    raise TypeError(
        f"Unsupported engine result type: {type(result).__name__}"
    )


def calculate_fluid_properties(request):
    """
    Unified fluid properties adapter.

    Supported:
    - water_steam_pt
    - pure_gas_pr
    - custom_gas_pr
    - gas_mixture_pr
    """

    if not isinstance(request, dict):
        raise TypeError("request must be a dictionary")

    kind = request.get("fluid_type")

    if kind == "water_steam_pt":
        from v1_8_1.steam_water_engine import (
            calculate_water_steam_pt
        )

        result = calculate_water_steam_pt(
            request["pressure_mpa"],
            request["temperature_k"]
        )

        return _normalize_result(result)

    elif kind == "pure_gas_pr":
        from v1_8_3.peng_robinson_engine import (
            calculate_peng_robinson
        )

        result = calculate_peng_robinson(
            request["component"],
            request["pressure_mpa"],
            request["temperature_k"],
            request.get("phase", "vapor")
        )

        return _normalize_result(result)

    elif kind == "custom_gas_pr":
        from v1_8_4.custom_fluid import (
            CustomFluid,
            to_gas_component
        )

        raw = request["fluid"]

        fluid = (
            raw
            if isinstance(raw, CustomFluid)
            else CustomFluid(**raw)
        )

        from v1_8_3.peng_robinson_engine import (
            calculate_peng_robinson
        )

        result = calculate_peng_robinson(
            to_gas_component(fluid),
            request["pressure_mpa"],
            request["temperature_k"],
            request.get("phase", "vapor")
        )

        return _normalize_result(result)

    elif kind == "gas_mixture_pr":
        from v1_8_5.mixture_engine import (
            calculate_pr_mixture
        )

        result = calculate_pr_mixture(
            request["components"],
            request["pressure_mpa"],
            request["temperature_k"],
            request.get("kij")
        )

        return _normalize_result(result)

    elif kind == "water_saturation_pressure":
        raise NotImplementedError(
            "Water saturation dispatch is not yet connected. "
            "Use the V1.8.2 engine directly."
        )

    else:
        raise ValueError(
            f"Unsupported fluid_type: {kind}"
        )
