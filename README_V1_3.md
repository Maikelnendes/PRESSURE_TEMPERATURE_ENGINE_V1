# PRESSURE AND TEMPERATURE ENGINE – V1.3 ADD-ON

## Install
Extract into `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1` and merge only:
`v1_3`, `tests_v1_3`, and `examples_v1_3`. Do not overwrite V1.0, V1.1, or V1.2.

## Test
`python -m unittest discover -s tests_v1_3 -v`

## Example
`python -m examples_v1_3.advanced_temperature_example`

## Modules
- Sensible heat: Q = m * cp * (T2 - T1)
- Heat-transfer rate: Qdot = U * A * delta_T
- Lumped thermal energy balance
- Analytical transient response for C*dT/dt = P - UA*(T - Tamb)
- Explicit Euler time step
- Temperature minimum/maximum screening
- Calculation traces and unit tests

## SI units
kg, J/(kg K), K, J, W, W/(m2 K), m2, W/K, J/K, seconds.

## Engineering limitations
1. Sensible heat assumes constant specific heat; no phase change or latent heat.
2. U*A*delta_T uses a representative temperature difference, not a full heat-exchanger LMTD rating.
3. Energy balance assumes constant heat input/loss during the time step.
4. Transient model assumes a well-mixed/lumped body, constant C, UA and ambient temperature. Check lumped-capacitance applicability (e.g. Biot number) for real solids.
5. Explicit Euler is time-step sensitive; check time-step convergence.
6. Temperature screening is only a comparison to user-entered limits, not a certified alarm, trip or safety instrument.
7. This is an engineering calculation aid, not a substitute for validated process data, applicable codes, independent verification or engineering review.
