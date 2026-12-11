"""
PRESSURE TEMPERATURE ENGINE
V2.0.2 - Central Engine Registry

Menghubungkan calculation registry V1.7 dan fluid service V1.8.6.
Tidak mengubah source code V1.
"""

from dataclasses import asdict, is_dataclass
from typing import Any


# ============================================================
# FLUID PROPERTY ENGINES
# Hanya engine yang sudah tersedia pada V1.8.6.
# ============================================================

FLUID_ENGINES = {
    "water_steam_pt": {
        "name": "Water / Steam Properties (P-T)",
        "category": "Fluid Properties",
        "source": "v1_8_6.fluid_service",
        "status": "REGISTERED",
    },
    "pure_gas_pr": {
        "name": "Pure Gas - Peng Robinson",
        "category": "Fluid Properties",
        "source": "v1_8_6.fluid_service",
        "status": "REGISTERED",
    },
    "custom_gas_pr": {
        "name": "Custom Gas - Peng Robinson",
        "category": "Fluid Properties",
        "source": "v1_8_6.fluid_service",
        "status": "REGISTERED",
    },
    "gas_mixture_pr": {
        "name": "Gas Mixture - Peng Robinson",
        "category": "Fluid Properties",
        "source": "v1_8_6.fluid_service",
        "status": "REGISTERED",
    },
}


# ============================================================
# LEGACY CALCULATION REGISTRY
# ============================================================

def _load_legacy_registry():
    try:
        from v1_7.calculation_registry import (
            CALCULATIONS,
            get_calculation,
            execute_calculation,
        )

        return CALCULATIONS, get_calculation, execute_calculation

    except Exception as exc:
        raise RuntimeError(
            f"Gagal memuat Calculation Registry V1.7: {exc}"
        ) from exc


def _normalize_definition(definition: Any) -> dict:
    """Mengubah definisi kalkulasi menjadi metadata sederhana."""

    if is_dataclass(definition):
        data = asdict(definition)
    elif isinstance(definition, dict):
        data = dict(definition)
    else:
        data = {
            "key": getattr(definition, "key", ""),
            "label": getattr(definition, "label", ""),
            "category": getattr(definition, "category", ""),
            "description": getattr(definition, "description", ""),
            "adapter_name": getattr(definition, "adapter_name", ""),
        }

    fields = data.get("fields", [])

    normalized_fields = []
    for field in fields:
        if is_dataclass(field):
            normalized_fields.append(asdict(field))
        elif isinstance(field, dict):
            normalized_fields.append(dict(field))
        else:
            normalized_fields.append({
                "key": getattr(field, "key", ""),
                "label": getattr(field, "label", ""),
                "unit": getattr(field, "unit", ""),
                "default": getattr(field, "default", None),
            })

    data["fields"] = normalized_fields
    return data


def get_legacy_calculations() -> list:
    """Mengambil seluruh kalkulasi yang terdaftar pada V1.7."""

    calculations, _, _ = _load_legacy_registry()

    if isinstance(calculations, dict):
        definitions = calculations.values()
    else:
        definitions = calculations

    return [
        _normalize_definition(item)
        for item in definitions
    ]


def get_calculation_definition(calculation_key: str):
    """Mengambil satu definisi kalkulasi berdasarkan key."""

    _, get_calculation, _ = _load_legacy_registry()
    definition = get_calculation(calculation_key)

    if definition is None:
        raise KeyError(
            f"Kalkulasi '{calculation_key}' tidak ditemukan."
        )

    return definition


def execute_legacy_calculation(
    calculation_key: str,
    values: dict,
):
    """Menjalankan kalkulasi melalui engine V1.7."""

    _, _, execute_calculation = _load_legacy_registry()

    return execute_calculation(
        calculation_key,
        values,
    )


# ============================================================
# FLUID ENGINE REGISTRY
# ============================================================

def get_fluid_engines() -> dict:
    return {
        key: dict(value)
        for key, value in FLUID_ENGINES.items()
    }


def get_fluid_engine(engine_key: str) -> dict:
    engine = FLUID_ENGINES.get(engine_key)

    if engine is None:
        raise KeyError(
            f"Fluid engine '{engine_key}' tidak terdaftar."
        )

    return dict(engine)


# ============================================================
# COMPLETE ENGINE CATALOG
# ============================================================

def get_engine_catalog() -> dict:
    legacy = get_legacy_calculations()
    fluid = get_fluid_engines()

    return {
        "application_version": "2.0.2",
        "legacy_calculation_count": len(legacy),
        "fluid_engine_count": len(fluid),
        "legacy_calculations": legacy,
        "fluid_engines": fluid,
    }


def get_registry_summary() -> dict:
    """Ringkasan jumlah engine yang berhasil dimuat."""

    try:
        legacy = get_legacy_calculations()
        legacy_status = "AVAILABLE"
        legacy_error = None
    except Exception as exc:
        legacy = []
        legacy_status = "ERROR"
        legacy_error = str(exc)

    try:
        from v1_8_6.fluid_service import calculate_fluid_properties

        fluid_status = (
            "AVAILABLE"
            if callable(calculate_fluid_properties)
            else "ERROR"
        )
        fluid_error = None
    except Exception as exc:
        fluid_status = "ERROR"
        fluid_error = str(exc)

    return {
        "application_version": "2.0.2",
        "legacy_calculations": len(legacy),
        "fluid_engines": len(FLUID_ENGINES),
        "legacy_registry_status": legacy_status,
        "fluid_service_status": fluid_status,
        "legacy_error": legacy_error,
        "fluid_error": fluid_error,
        "overall_status": (
            "READY"
            if legacy_status == "AVAILABLE"
            and fluid_status == "AVAILABLE"
            else "PARTIAL"
        ),
    }
