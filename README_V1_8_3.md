# PRESSURE & TEMPERATURE ENGINE – V1.8.3 ADDON

## Peng-Robinson Real Gas EOS

This addon implements the Peng-Robinson (1976) cubic equation of state for a pure component.

### Features
- Compressibility factor Z from the Peng-Robinson cubic EOS.
- Positive real compressibility roots.
- Vapor-root (largest Z) and liquid-root (smallest Z) selection.
- Real-gas density and molar volume.
- Reduced temperature, reduced pressure, alpha, A and B parameters.
- Input validation and unit tests.

### Install
Extract the ZIP into the project root `PRESSURE_TEMPERATURE_ENGINE_V1`.
No additional third-party package is required for this addon.

### Run tests
`python -m unittest discover -s tests_v1_8_3 -p "test_*.py" -v`

### Run example
`python -m examples_v1_8_3.peng_robinson_example`

### Input units
- Pressure: MPa absolute.
- Temperature and critical temperature: K.
- Critical pressure: MPa absolute.
- Molar mass: kg/mol.
- Acentric factor: dimensionless.

### Scope and engineering notes
- Pure-component Peng-Robinson EOS only. No mixture combining rules, binary interaction parameters, fugacity-coefficient equilibrium, phase envelope, or flash calculation in this version.
- `phase="vapor"` selects the largest positive real Z root; `phase="liquid"` selects the smallest positive real Z root. This is root selection, not a rigorous thermodynamic stability determination. A stable phase requires additional fugacity/stability analysis.
- The EOS is an approximate thermodynamic model. Accuracy depends on component data and operating conditions; polar/associating fluids and near-critical behavior may require a more suitable model or validated property package.
- This is not a pressure-vessel/piping design code, relief sizing method, or certified process-safety system. Validate against trusted property data and applicable engineering requirements before safety-critical use.
