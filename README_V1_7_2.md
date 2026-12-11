# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.7.2 ADDON

## Purpose
Adds the five top-level analysis categories requested for the Calculation Workspace while preserving the V1.7.1 Fluid Selection panel.

## Categories
1. Pressure Calculation — existing ideal-gas pressure, hydrostatic pressure, and gauge-to-absolute conversion methods.
2. Temperature Calculation — existing ideal-gas temperature, sensible heat, heat-transfer rate, thermal energy balance, and lumped transient methods.
3. Fluid Flow Calculation — existing Darcy-Weisbach and Hazen-Williams methods.
4. Thermodynamic Analysis — visible but not enabled. A validated state-property workflow (including IAPWS-IF97 for steam/water and an appropriate real-gas EOS) is not yet connected.
5. Safety Limit Analysis — visible but not enabled. Although the V1.4 screening engine exists, a dedicated GUI input form and reviewed pressure-basis/limit workflow are not yet connected.

Only methods already present in the V1.7 calculation registry are exposed as runnable. No placeholder formula is executed. The UI explicitly marks the two unimplemented categories and disables the Run button for them.

## Engineering reference discipline
- The category selector is navigation only; it does not assert code compliance.
- Existing equations retain the assumptions and limitations documented in the original V1.0–V1.6.2 engines and adapters.
- Darcy-Weisbach is limited to the engine's supported steady, single-phase incompressible flow domain.
- Hazen-Williams is an empirical water-flow method for full, pressurized pipes; it is not a general-fluid equation.
- The ideal-gas methods remain ideal-gas approximations.
- Thermodynamic property calculations and safety limit evaluations are not enabled by this addon.
- Standards and code checks (e.g. ASME BPVC, ASME B31.3, API) must be implemented as distinct workflows with edition, scope, inputs, assumptions, and verification; merely naming a standard is not a compliance check.

## Installation
From `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`:
1. Back up the current `v1_7` and `v1_7_1` folders.
2. Extract this addon.
3. Merge the included `v1_7` folder into the project root, replacing `v1_7/gui.py` only.
4. Copy `v1_7_2` and `tests_v1_7_2` into the project root.
5. Ensure the existing `v1_7_1/fluid_catalog.py`, `v1_7/calculation_registry.py`, `v1_6_1`, and `v1_6_2` packages remain present.
6. Do not overwrite the V1.0–V1.6.2 engines.

## Tests
```powershell
python -m unittest discover -s tests_v1_7_2 -p "test_*.py" -v
python -m py_compile .\v1_7\gui.py .\v1_7_2\category_catalog.py
```

Then launch:
```powershell
python run_v1_7.py
```

## Status
This addon updates category navigation only. The new UI and tests require execution in the user's complete project environment. Passing category catalog tests does not prove the full desktop GUI or engineering calculations are validated.
