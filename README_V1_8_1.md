# V1.8.1 – Steam & Water Properties Engine Addon

## Purpose
Adds an isolated H2O property engine based on IAPWS-IF97 through the
`iapws` Python package. It does not overwrite V1.7.2 or modify the GUI.

## Install
Extract ZIP contents into the project root:
`C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`

Required package:
```powershell
python -m pip install iapws
```

## API
```python
from v1_8_1.steam_water_engine import calculate_water_steam_pt, calculate_saturated_state

water = calculate_water_steam_pt(pressure_mpa=3.0, temperature_k=300.0)
steam = calculate_water_steam_pt(pressure_mpa=1.0, temperature_k=500.0)
sat_vapor = calculate_saturated_state(pressure_mpa=1.0, quality=1.0)
```

Pressure is absolute MPa. Temperature is K. Quality x is 0..1:
x=0 saturated liquid, x=1 saturated vapor, intermediate x two-phase mixture.

## Returned properties
Density, specific volume, enthalpy, entropy, Cp, Cv, viscosity and thermal
conductivity (when available), phase classification, model, source and assumptions.

## Test
```powershell
python -m unittest discover -s tests_v1_8_1 -p "test_*.py" -v
```

## Example
```powershell
python -m examples_v1_8_1.steam_water_example
```

## Engineering limitations
- Pure H2O equilibrium properties only; not mixtures, brines or contaminants.
- Pressure must be absolute, not gauge.
- The IAPWS-IF97 formulation has a defined validity domain and region-specific
  restrictions. Verify every state against the official domain.
- Phase classification is saturation-based where possible; near-critical and
  boundary states need additional review.
- This addon reports properties; it does not yet perform pipe pressure-drop,
  heat-transfer, transient coupled P-T, vessel design or relief sizing.
- Results are not a certified industrial safety determination. Independently
  verify property values, units, assumptions and applicable design requirements.
- The `iapws` package reports GPL-3.0; review licensing before commercial
  redistribution or bundling.
