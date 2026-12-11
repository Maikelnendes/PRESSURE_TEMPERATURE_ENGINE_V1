# PRESSURE & TEMPERATURE ENGINE – V1.8.2 ADDON

## Features
- Saturated liquid/vapor properties from absolute pressure.
- Saturated liquid/vapor properties from saturation temperature.
- Equilibrium two-phase properties from pressure and steam quality.
- Steam quality from pressure and enthalpy, only when enthalpy lies between saturated liquid and vapor values.

## Install
1. Extract this ZIP into the project root `PRESSURE_TEMPERATURE_ENGINE_V1`.
2. Keep the folders `v1_8_2`, `tests_v1_8_2`, and `examples_v1_8_2` at project root.
3. Ensure `iapws` is installed: `python -m pip install iapws`.

## Run tests
`python -m unittest discover -s tests_v1_8_2 -p "test_*.py" -v`

## Run example
`python -m examples_v1_8_2.water_properties_example`

## Units and scope
- Pressure: MPa absolute.
- Temperature: K.
- Enthalpy: kJ/kg.
- Density: kg/m3.
- Quality x: dimensionless, 0 to 1.
- Pure water/steam equilibrium properties only. Mixtures, contaminants, non-equilibrium flow, pressure drop, heat transfer, vessel design, piping design, and relief sizing are outside this addon's scope.
- Saturation functions are restricted below the critical point because saturated liquid/vapor distinction and quality cease to be meaningful at the critical point.
- IAPWS-IF97 is a thermodynamic property formulation, not a mechanical design code. Verify applicable engineering standards and independently validate outputs before safety-critical use.
