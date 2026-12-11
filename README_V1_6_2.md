# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.6.2 ADDON

## Purpose
V1.6.2 connects the structured formula/trace records from V1.6.1 to verified public calculation functions in the original V1.0–V1.6 source tree. Adapters call the original engine first; they package the returned result and actual input values into a trace. They do not replace the original calculations.

## Installation
Extract/copy these three folders into the project root `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`:

- `v1_6_2/`
- `tests_v1_6_2/`
- `examples_v1_6_2/`

Keep existing `v1_6_1/`, V1.0–V1.6 source folders and baselines unchanged. V1.6.2 imports `v1_6_1.calculation_trace`, so V1.6.1 must remain installed.

## Adapter coverage
- V1.0: ideal-gas pressure, inverse ideal-gas temperature, sensible heat, temperature after heat, explicit lumped heat-input/loss step, upper-limit utilization.
- V1.1: ideal/real gas pressure through `calculate_gas_pressure`; real-gas Z remains user supplied.
- V1.2: ideal/constant-Z real-gas pressure facade, hydrostatic increment/absolute pressure, Darcy-Weisbach total pressure drop, Hazen-Williams pressure drop, pressure conversion, gauge/absolute conversion.
- V1.3: sensible heat, heat-transfer rate, thermal energy balance, analytical lumped transient, explicit Euler step.
- V1.4: combined process pressure/temperature screening.
- V1.5: individual benchmark case execution.
- V1.6: pass-through orchestration wrapper using the original injected callback interface.

## Commands
Run tests from the project root:

```powershell
python -m unittest discover -s tests_v1_6_2 -p "test_*.py" -v
```

Run example:

```powershell
python -m examples_v1_6_2.legacy_integration_example
```

## Important engineering notes
- Trace values are taken from the original engine return values. Display steps are explanatory arithmetic based on the same inputs/results; they are not a second independent calculation engine.
- The adapter does not silently convert units. Pass units exactly as required by the source function.
- Darcy-Weisbach is limited to the source implementation's steady, single-phase, incompressible-flow assumptions; its transitional Reynolds range is rejected by the original engine.
- Hazen-Williams is the source's empirical method for water in full, pressurized pipes only.
- V1.1 real-gas compressibility factor Z is user supplied; this is not a full EOS calculation.
- V1.3 lumped thermal assumptions and constant parameters remain those of the original implementation.
- V1.4 is screening against entered limits, not a certified protection system.
- V1.5 benchmark comparison is not plant/model certification.
- V1.6 remains callback orchestration, not a fully coupled thermodynamic process model. The V1.6.2 wrapper does not invent missing physical coupling.

This software is an engineering development aid, not a certified industrial safety instrument or substitute for independent engineering review and applicable codes.
