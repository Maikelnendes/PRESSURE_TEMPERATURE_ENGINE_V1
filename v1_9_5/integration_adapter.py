from __future__ import annotations
from typing import Any
from v1_8_3.peng_robinson_engine import GasComponent
from v1_8_4.custom_fluid import CustomFluid

_TYPE_MAP = {
    "water_steam": "water_steam_pt",
    "pure_gas": "pure_gas_pr",
    "custom_gas": "custom_gas_pr",
    "gas_mixture": "gas_mixture_pr",
}

def _positive(name: str, value: Any) -> float:
    if isinstance(value, bool) or not isinstance(value, (int, float)) or value <= 0:
        raise ValueError(f"{name} must be a positive number")
    return float(value)

def build_engine_request(database, fluid_id: str, pressure_mpa: float,
                         temperature_k: float, **extra: Any) -> dict:
    """Translate a V1.9.1 database record to a V1.8.6 dispatcher request.

    For gas_mixture, pass `components` in the exact format accepted by
    v1_8_5.mixture_engine.calculate_pr_mixture. Composition is not stored
    in the current V1.9.1 FluidRecord schema.
    """
    pressure_mpa = _positive("pressure_mpa", pressure_mpa)
    temperature_k = _positive("temperature_k", temperature_k)
    record = database.get(fluid_id)
    if record is None:
        raise KeyError(fluid_id)
    if record.fluid_type not in _TYPE_MAP:
        raise ValueError(f"Unsupported database fluid_type: {record.fluid_type}")

    request = {
        "fluid_type": _TYPE_MAP[record.fluid_type],
        "pressure_mpa": pressure_mpa,
        "temperature_k": temperature_k,
        "fluid_id": record.fluid_id,
        "fluid_name": record.name,
        "data_source": record.data_source,
    }

    if record.fluid_type in {"pure_gas", "custom_gas"}:
        fields = {
            "name": record.name,
            "critical_temperature_k": record.critical_temperature_k,
            "critical_pressure_mpa": record.critical_pressure_mpa,
            "acentric_factor": record.acentric_factor,
            "molar_mass_kg_mol": record.molar_mass_kg_mol,
        }
        missing = [k for k, v in fields.items() if v is None]
        if missing:
            raise ValueError(f"Fluid '{fluid_id}' missing properties: {', '.join(missing)}")
        if record.fluid_type == "pure_gas":
            request["component"] = GasComponent(**fields)
        else:
            request["fluid"] = CustomFluid(
                **fields, data_source=record.data_source, notes=record.notes or ""
            )
    elif record.fluid_type == "gas_mixture":
        components = extra.pop("components", None)
        if not components:
            raise ValueError(
                "gas_mixture requires non-empty 'components'; "
                "V1.9.1 FluidRecord does not store mixture composition."
            )
        request["components"] = components

    reserved = set(request) | {"fluid_type", "pressure_mpa", "temperature_k"}
    conflicts = reserved.intersection(extra)
    if conflicts:
        raise ValueError(f"extra arguments cannot override reserved fields: {sorted(conflicts)}")
    request.update(extra)
    return request
