# PRESSURE AND TEMPERATURE ENGINE – V1.2 ADD-ON

## Installation
Extract this add-on into the existing project root:
`C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`

Merge the new folders `v1_2`, `tests_v1_2`, and `examples_v1_2`.
Do not replace or delete V1.0 or V1.1 files.

## Run tests
```powershell
python -m unittest discover -s tests_v1_2 -v
```

## Run example
```powershell
python -m examples_v1_2.advanced_pressure_example
```

## Included
- Ideal-gas and simplified real-gas pressure functions
- Pressure unit conversions: Pa, kPa, bar, MPa, psi, mmHg
- Gauge/absolute pressure conversions
- Hydrostatic liquid pressure
- Darcy-Weisbach pressure loss including minor-loss K
- Hazen-Williams water-pipe head loss and equivalent pressure loss
- Calculation traces and unit tests

## Engineering assumptions and limits
1. All internal pressure values are Pa; temperature is K; dimensions are SI.
2. Darcy-Weisbach is for steady, single-phase, incompressible pipe flow. It uses Darcy friction factor. Laminar flow uses 64/Re; turbulent flow uses the Swamee-Jain approximation. Transitional flow 2300 <= Re < 4000 is rejected for manual review.
3. Hazen-Williams is an empirical water-pipe method for full, pressurized pipes. Do not apply it to gas, steam, or arbitrary fluids.
4. Hydrostatic pressure assumes static fluid with uniform density and constant gravity.
5. Real-gas calculation uses the user-supplied constant Z factor. It is not a full equation-of-state model and does not calculate Z from P/T.
6. This add-on is an engineering calculation aid, not a certified safety instrument or substitute for applicable codes, design review, or independent validation.
