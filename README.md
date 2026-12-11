# PRESSURE AND TEMPERATURE SAFETY ANALYSIS
## V1.0 — Fundamental Calculation Engine

### Scope
A modular Python calculation foundation for pressure and temperature analysis.
V1.0 includes:
- Ideal-gas pressure from `P_abs * V = m * R_specific * T`.
- Inverse ideal-gas temperature calculation.
- Sensible heat `Q = m * cp * delta_T`.
- Lumped thermal temperature response and one explicit-Euler transient step.
- Upper design-limit screening for pressure and temperature.
- User-defined fluid property data structure.
- Unit conversion helpers and unit tests.

### Requirements
- Python 3.10 or newer (uses modern type annotations).
- No third-party packages required for V1.0.

### Run
From this folder:
```bash
python -m unittest discover -s tests -v
python -m examples.basic_process_example
```

### Important model limitations
1. The ideal-gas pressure model applies only when the selected process can reasonably be represented as a fixed mass of ideal gas in a rigid volume. It is not a universal pressure model.
2. The thermal model is a lumped, constant-specific-heat energy balance. It does not yet include phase change, spatial temperature gradients, variable properties, reaction heat, shaft work, or detailed heat-transfer correlations.
3. `FluidProperties` is a property container, not a property database. Users must provide validated properties at the relevant operating conditions.
4. Pressure checks require pressure and design limit to use the same basis (both absolute or both gauge). The example labels its calculated pressure as absolute.
5. Safety results are preliminary screening indicators only. They are not a substitute for applicable design-code calculations, relief-device sizing, HAZOP/LOPA, instrumented protection design, or review by a qualified engineer.

### V1.1 candidates
- Add liquid incompressibility/bulk-modulus model and gas equation-of-state selection.
- Add explicit pressure basis and unit metadata to all input/result objects.
- Add variable-property and heat-loss models with validation.
- Add calculation trace and benchmark reference cases.
- Add GUI after calculation APIs and tests are stabilized.
