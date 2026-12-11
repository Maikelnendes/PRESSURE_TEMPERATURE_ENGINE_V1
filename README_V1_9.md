# PRESSURE & TEMPERATURE ENGINE – V1.9 ADDON

This package adds four independent modules without modifying V1.8.x.

## Modules
- V1.9.1 Fluid Database Management: SQLite CRUD, search, source metadata, request-payload builder.
- V1.9.2 Calculation History: SQLite records for inputs, results, traces, status, and timestamp.
- V1.9.3 Engineering Report Generator: report payload and PDF export (ReportLab).
- V1.9.4 Benchmark & Quality Assurance: callable QA checks, PASS/FAIL summary, JSON report.

## Installation
Extract the contents of this ZIP into the project root:
`C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`

Do not extract the outer folder as a nested folder. The result should place `v1_9_1`, `v1_9_2`, etc. beside `v1_8_1`...`v1_8_7`.

Optional PDF dependency:
```powershell
python -m pip install -r .\requirements_v1_9.txt
```

## Tests (run separately)
```powershell
python -m unittest discover -s tests_v1_9_1 -v
python -m unittest discover -s tests_v1_9_2 -v
python -m unittest discover -s tests_v1_9_3 -v
python -m unittest discover -s tests_v1_9_4 -v
```

Combined V1.9 regression:
```powershell
python -m unittest discover -s tests_v1_9_1 -v
python -m unittest discover -s tests_v1_9_2 -v
python -m unittest discover -s tests_v1_9_3 -v
python -m unittest discover -s tests_v1_9_4 -v
```

## Demo
```powershell
python .\examples_v1_9\run_v1_9_demo.py
```
Creates `examples_v1_9/demo_output/` with demo SQLite databases, a PDF, and QA JSON.

## V1.8.6 integration contract
`FluidDatabase.to_property_request()` produces a request payload with `fluid_type`,
`pressure_mpa`, `temperature_k`, and a `component` dictionary for pure/custom gas.
The V1.8.6 `calculate_fluid_properties(request)` API can be called by the host
application after adapting its request schema. The adapter is deliberately not
hardwired because the exact V1.8.6 request contract may differ by installation.
Do not assume a successful request build means the EOS calculation was executed.

Calculation history is intentionally generic: call `history.add(...)` after the
host engine returns its output. Pass the actual input, result, and calculation trace.

QA is an extensible runner. Register actual V1.8.x benchmark and regression functions
as `QACheck` instances. The included demo checks only local database/history behavior;
it does NOT certify or benchmark thermodynamic models.

## Units and data governance
- Pressure: absolute MPa.
- Temperature: K.
- Molar mass: kg/mol.
- Critical pressure: MPa; critical temperature: K.
- Every fluid record requires a data source. Do not treat illustrative data as verified.
- Mixtures need composition and binary interaction parameters supplied separately; this
  simple database schema does not claim to represent full mixture specifications.

## Engineering limitations
This is a software workflow and record-management addon, not a certified safety system.
Property models and outputs must be independently validated for the intended fluid,
range, phase, and application. It does not perform ASME/API code design verification.
