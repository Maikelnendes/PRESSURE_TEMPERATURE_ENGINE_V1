# PRESSURE AND TEMPERATURE ENGINE – V1.8.7
## Fluid Properties Validation & Benchmark

### Purpose
V1.8.7 adds request validation, property-result plausibility checks, and deterministic regression benchmarks. It does not modify V1.8.1–V1.8.6.

### Installation
Extract this add-on into the project root:
`C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`

Expected folders:
- `v1_8_7`
- `tests_v1_8_7`
- `examples_v1_8_7`

### Tests
Run:
```powershell
python -m unittest discover -s tests_v1_8_7 -p "test_*.py" -v
```

Run benchmark example:
```powershell
python .\examples_v1_8_7\run_v1_8_7_validation.py
```

### Scope
- Validate supported fluid type and common input ranges.
- Check positive density and positive compressibility factor when those fields are present.
- Run water/steam IAPWS-IF97 reference checks.
- Run methane Peng-Robinson regression checks.
- Produce a structured benchmark report.

### Reference and interpretation
The water/steam points are IAPWS-IF97 reference values for pure water.
The methane Peng-Robinson expected values are project regression values used to detect unintended code changes. They are NOT experimental data and do NOT establish the accuracy of Peng-Robinson against real methane measurements.

### Limitations
- The checks do not certify a process, pressure vessel, piping system, relief device, or industrial safety function.
- No rigorous phase stability, fugacity, flash calculation, gas-mixture experimental benchmark, or phase-envelope validation is included.
- The property plausibility checker checks only recognized fields; a result without those fields is marked NOT_EVALUATED.
- Engineering use requires independent validation against a trusted property database or measured data over the actual operating range.
