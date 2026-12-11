# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.1 ADD-ON

## Scope
V1.1 adds a separate `v1_1` package and does not overwrite V1.0 files.

### Included
- Fluid models: `ideal_gas`, `real_gas`, `incompressible_liquid`.
- User-defined fluid properties: density, specific heat, reference state, gas constant, Z, optional liquid bulk modulus.
- Validation with ERROR/WARNING issues and checked-field trace.
- In-memory fluid catalog.
- Gas pressure calculation: `P_abs = m * Z * R_specific * T / V`.
- Calculation trace for the gas pressure equation.
- Unit tests.

### Run from the project root
```powershell
python -m unittest discover -s tests_v1_1 -v
python -m examples_v1_1.custom_fluid_example
```

### Important limitations
- Fluid properties are user-supplied; this package is not a verified fluid-property database.
- The real-gas model uses a user-supplied compressibility factor Z. It does not calculate Z from an equation of state.
- The incompressible-liquid model currently validates liquid properties only. It does not yet calculate liquid pressure drop or pressure response.
- Density and specific heat are stored as reference properties and are not yet adjusted with pressure or temperature.
- V1.1 checks data consistency, not the accuracy or suitability of the supplied property values.
- Do not use illustrative example values for plant design or safety decisions.
- This is not a certified safety instrument, relief sizing tool, or code-compliance calculation.
