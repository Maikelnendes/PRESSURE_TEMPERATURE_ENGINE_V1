# V1.9.5 – Integration Adapter V1

## Installation
Extract this ZIP into `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`.
Merge only the new `v1_9_5` and `tests_v1_9_5` folders. Do not overwrite existing files.

## Run
```powershell
python -m unittest discover -s tests_v1_9_5 -v
```

## Adapter mapping
- `water_steam` -> `water_steam_pt`
- `pure_gas` -> `pure_gas_pr`, with dictionary properties converted to `GasComponent`
- `custom_gas` -> `custom_gas_pr`, with properties converted to `CustomFluid` under the `fluid` key
- `gas_mixture` -> `gas_mixture_pr`, but caller must provide `components` in the exact schema expected by V1.8.5. V1.9.1 does not persist mixture composition.

`calculate_from_database()` runs V1.8.6 and returns fluid metadata, request metadata, normalized result, timestamp, and status.

## Scope and cautions
This is an additive adapter and does not modify V1.8.x or V1.9.1–V1.9.4. It does not yet connect history, PDF reporting, or QA. Water saturation dispatch remains unsupported by the current V1.8.6 service. Run tests in the actual project environment before treating this adapter as accepted.
