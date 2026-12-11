
"""Regression benchmarks for V1.8.7.

Methane values are regression baselines for the current project
implementation. They are NOT experimental validation data.

Historical methane reference values are retained for traceability.
"""

from dataclasses import asdict, is_dataclass
import math


def _mapping(result):
    if isinstance(result, dict):
        return result
    if is_dataclass(result):
        return asdict(result)
    if hasattr(result, "__dict__"):
        return vars(result)
    raise TypeError("Unsupported result type")


def _get(data, *names):
    for name in names:
        if name in data:
            return data[name]
    raise KeyError(f"None of these result fields were found: {names}")


def _close(actual, expected, rel_tol, abs_tol):
    return math.isclose(
        float(actual),
        float(expected),
        rel_tol=rel_tol,
        abs_tol=abs_tol,
    )


def run_regression_benchmarks():
    """Run deterministic regression checks."""

    from v1_8_1.steam_water_engine import calculate_water_steam_pt
    from v1_8_3.peng_robinson_engine import (
        GasComponent,
        calculate_peng_robinson,
    )

    results = []

    # IAPWS-IF97 reference: P=3 MPa, T=300 K.
    water = _mapping(calculate_water_steam_pt(3.0, 300.0))

    water_density = _get(water, "density_kg_m3")
    water_h = _get(
        water,
        "enthalpy_kj_kg",
        "specific_enthalpy_kj_kg",
    )

    results.append({
        "name": "IAPWS97_water_3MPa_300K_density",
        "actual": float(water_density),
        "expected": 997.852940098482,
        "unit": "kg/m3",
        "tolerance": "relative 1e-6",
        "passed": _close(
            water_density, 997.852940098482, 1e-6, 1e-8
        ),
        "reference_type": "IAPWS-IF97 reference value",
    })

    results.append({
        "name": "IAPWS97_water_3MPa_300K_enthalpy",
        "actual": float(water_h),
        "expected": 115.33127302143888,
        "unit": "kJ/kg",
        "tolerance": "relative 1e-6",
        "passed": _close(
            water_h, 115.33127302143888, 1e-6, 1e-8
        ),
        "reference_type": "IAPWS-IF97 reference value",
    })

    # Methane PR regression point: P=1 MPa, T=300 K.
    methane = GasComponent(
        name="Methane",
        critical_temperature_k=190.56,
        critical_pressure_mpa=4.5992,
        acentric_factor=0.011,
        molar_mass_kg_mol=0.016043,
    )

    gas = _mapping(
        calculate_peng_robinson(
            methane, 1.0, 300.0, phase="vapor"
        )
    )

    z = _get(gas, "compressibility_factor", "z_factor", "Z")
    density = _get(gas, "density_kg_m3")

    # Current implementation regression baseline.
    results.append({
        "name": "PR_methane_1MPa_300K_Z",
        "actual": float(z),
        "expected": 0.978590584841005,
        "unit": "-",
        "tolerance": "absolute 2e-10",
        "passed": _close(
            z, 0.978590584841005, 0.0, 2e-10
        ),
        "reference_type": "project implementation regression baseline",
        "historical_reference": 0.97860119,
        "historical_reference_status": "unverified",
    })

    results.append({
        "name": "PR_methane_1MPa_300K_density",
        "actual": float(density),
        "expected": 6.572477540114325,
        "unit": "kg/m3",
        "tolerance": "absolute 2e-9",
        "passed": _close(
            density, 6.572477540114325, 0.0, 2e-9
        ),
        "reference_type": "project implementation regression baseline",
        "historical_reference": 6.572406,
        "historical_reference_status": "unverified",
    })

    passed = all(item["passed"] for item in results)

    return {
        "module": "V1.8.7",
        "benchmark_type": "regression",
        "status": "PASS" if passed else "FAIL",
        "passed": sum(item["passed"] for item in results),
        "total": len(results),
        "results": results,
        "limitations": [
            "Methane PR values are implementation regression baselines, not experimental validation.",
            "Historical methane references remain unverified.",
            "Water/steam references apply to pure H2O under IAPWS-IF97.",
            "No mixture flash, fugacity stability, or phase-envelope validation is performed.",
        ],
    }
