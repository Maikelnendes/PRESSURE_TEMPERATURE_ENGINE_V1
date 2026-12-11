# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.7 ADDON

## Purpose
V1.7 introduces a PyQt5 desktop interface connected to the V1.6.2 verified legacy adapters and V1.6.1 formula catalog/trace. It is an additive addon: do not replace V1.0–V1.6.2 folders.

## Included
- `v1_7/calculation_registry.py`: validated GUI calculation registry and dispatcher.
- `v1_7/gui.py`: PyQt5 desktop interface with Calculation Workspace and Formula Library tabs.
- `run_v1_7.py`: desktop launcher.
- `tests_v1_7/`: headless dispatcher tests (do not require PyQt5).
- `examples_v1_7/registry_demo.py`: headless example.

## Supported GUI calculations
1. V1.0 ideal gas pressure.
2. V1.0 temperature from ideal gas pressure.
3. V1.3 sensible heat.
4. V1.3 heat-transfer rate.
5. V1.3 thermal energy balance.
6. V1.2 hydrostatic pressure.
7. V1.2 Darcy-Weisbach pressure drop.
8. V1.2 Hazen-Williams pressure drop.
9. V1.3 lumped thermal transient.
10. V1.2 gauge-to-absolute pressure.

Each option dispatches to the corresponding adapter in `v1_6_2/legacy_adapters.py`. The adapter calls the original engine and returns its trace. The GUI does not independently recalculate the engineering result.

## Installation
1. Extract this ZIP.
2. Copy `v1_7`, `tests_v1_7`, `examples_v1_7`, `run_v1_7.py`, and `README_V1_7.md` into the existing project root:
   `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`
3. Preserve all previous version folders.
4. Install PyQt5 in the same Python environment used for the project:
   `python -m pip install PyQt5`

## Run tests
From project root:

```powershell
python -m unittest discover -s tests_v1_7 -p "test_*.py" -v
python -m examples_v1_7.registry_demo
```

These tests verify the calculation dispatcher and actual engine/trace connection. They do not test the graphical rendering.

## Launch desktop GUI

```powershell
python run_v1_7.py
```

Alternative:

```powershell
python -m v1_7.gui
```

## Notes and limitations
- The GUI is an initial V1.7 calculation workspace, not yet project/database management or PDF reporting. Those remain planned for V1.8 and V1.9.
- Formula Library lists catalog entries; Calculation Workspace currently exposes the ten calculations listed above. Other catalog equations remain documented but are not yet exposed as interactive GUI workflows.
- V1.4 screening, V1.5 benchmark and V1.6 orchestration are not exposed as forms in this initial GUI because their structured input models need dedicated form design.
- PyQt5 must be installed to launch the desktop interface. Headless tests can run without PyQt5.
- Status labels describe calculation/screening execution only; they do not certify plant safety or code compliance.
- Validate engineering inputs, units, property data, physical assumptions, code requirements and results independently before any real industrial use.
