# Addon V1.8.4–V1.8.6

Additive package. It does not overwrite V1.8.1–V1.8.3.

## V1.8.4 — Custom Fluid Properties
Custom pure-component properties: name, critical temperature (K), critical pressure (MPa absolute), acentric factor, molar mass (kg/mol), data source, notes. Includes validation and JSON catalog CRUD. Adapter maps the record to the existing V1.8.3 GasComponent.

## V1.8.5 — Real Gas Mixture EOS
Peng–Robinson 1976 EOS with classical quadratic van der Waals one-fluid mixing rules. Composition is mole fraction; total must equal 1 within 1e-6. Optional symmetric binary interaction parameter matrix kij; default zero is an assumption and must not be treated as measured data. Returns vapor-root Z, density, mixture molecular weight and molar volume. Not a flash or phase-stability solver.

## V1.8.6 — Unified Fluid Property Service
`calculate_fluid_properties(request)` dispatches `water_steam_pt`, `pure_gas_pr`, `custom_gas_pr`, and `gas_mixture_pr`. Water saturation dispatch is intentionally not wired until the exact function name in the installed V1.8.2 addon is confirmed; call the V1.8.2 function directly for now.

## Install
Extract into `C:\\xampp\\htdocs\\PRESSURE_TEMPERATURE_ENGINE_V1` preserving folder names. Do not replace earlier version folders.

## Tests (PowerShell, from project root)
```powershell
python -m unittest discover -s tests_v1_8_4 -p "test_*.py" -v
python -m unittest discover -s tests_v1_8_5 -p "test_*.py" -v
python -m unittest discover -s tests_v1_8_6 -p "test_*.py" -v
```
Examples:
```powershell
python .\\examples_v1_8_4\\custom_fluid_example.py
python .\\examples_v1_8_5\\gas_mixture_example.py
python .\\examples_v1_8_6\\fluid_service_example.py
```

## Engineering limitations
P is absolute MPa; T/Tc are K; Pc is MPa; MW is kg/mol; density kg/m3. PR EOS is a property model, not a pressure vessel/piping design code or safety certification. Mixture calculation returns a vapor-root convention only and omits fugacity-based phase stability, flash calculations, phase envelopes, and rigorous vapor-liquid equilibrium. User must validate critical properties and kij against trusted references. This package is not yet integrated into the PyQt GUI and is not a certified safety system.
