# PRESSURE AND TEMPERATURE SAFETY ANALYSIS — V1.7.1 ADDON

## Purpose
Adds a controlled Fluid Selection panel to the existing V1.7 PyQt5 GUI without changing the legacy calculation engines. The addon is additive. Keep the V1.7 source and the V1.0–V1.6.2 folders as backups.

## Included
- `v1_7_1/fluid_catalog.py`: built-in fluid identities, phase/model eligibility, source notes, and gas-constant derivation.
- `v1_7/gui.py`: updated GUI with Fluid Selection and calculation guards.
- `tests_v1_7_1/test_fluid_catalog.py`: headless catalog tests.

## Fluid behavior in this release
- Dry Air, Nitrogen, Oxygen, Hydrogen, Methane: the GUI derives specific gas constant from `R_specific = R_universal / molar_mass` and supplies it to the existing ideal-gas pressure/temperature forms.
- Steam / Water Vapor: selection is visible, but the ideal-gas forms are blocked. IAPWS-IF97 property backend is not implemented yet.
- Water (Liquid): selection is visible, but the ideal-gas forms are blocked. State-dependent liquid property model is not implemented yet.
- Custom Fluid: selection is visible, but ideal-gas forms are blocked pending a dedicated property-entry/model workflow with source and validation.
- For calculations other than the two ideal-gas forms, Fluid Selection is currently descriptive metadata only. It does not silently inject fluid properties into hydrostatic, Darcy, Hazen-Williams, or thermal calculations.

## Standards and reference discipline
This addon does not claim that a molecular-weight table or the ideal-gas equation is itself a pressure-vessel/piping design code.
- Specific gas constant is derived from the universal molar gas constant and molecular mass: `R_specific = R_u / M`.
- Molecular-mass references: NIST Chemistry WebBook, SRD 69. See the NIST species pages (e.g. Nitrogen and Oxygen) and associated molecular-weight data.
- Universal gas constant: CODATA recommended value; value used here is 8.31446261815324 J/(mol K).
- Steam/water property calculations are reserved for IAPWS-IF97 implementation, using the official IAPWS industrial formulation release.
- Equipment design/code checks such as ASME BPVC Section VIII and ASME B31.3 are separate engineering workflows and are not performed by this addon.

## Installation
From the existing project root `C:\xampp\htdocs\PRESSURE_TEMPERATURE_ENGINE_V1`:
1. Back up the current `v1_7` folder.
2. Extract this addon.
3. Copy/merge the supplied `v1_7` folder into the project root, replacing only `v1_7/gui.py` with the included updated file.
4. Copy `v1_7_1` and `tests_v1_7_1` into the project root.
5. Do not delete or overwrite any V1.0–V1.6.2 folders.

## Test
```powershell
python -m unittest discover -s tests_v1_7_1 -p "test_*.py" -v
python -m unittest discover -s tests_v1_7 -p "test_*.py" -v
python -m py_compile .\v1_7\gui.py .\v1_7_1\fluid_catalog.py
```

## Run
```powershell
python run_v1_7.py
```

## Important engineering limitations
- Ideal-gas calculation is an approximation and is not a real-gas equation of state.
- This version does not provide phase-equilibrium calculations, saturation properties, or IAPWS steam tables.
- No fluid-specific heat capacity/density/viscosity database is activated by the selector yet.
- The selector must not be interpreted as code compliance or safety certification.
- Validate property data, state range, units, model applicability, and all engineering decisions independently before industrial use.

## Reference links
- NIST Chemistry WebBook, SRD 69 (molecular-weight entries): https://webbook.nist.gov/chemistry/
- CODATA / NIST fundamental physical constants: https://physics.nist.gov/cuu/Constants/
- IAPWS Industrial Formulation 1997 (IF97): https://www.iapws.org/relguide/IF97-Rev.html

## Source-package inspection note
The uploaded archive did not contain `v1_6_1/` or `v1_6_2/`, although the V1.7 GUI and dispatcher import those packages. They may exist in the user's working project but were not present in this archive. Therefore the new catalog tests and Python syntax checks can be run independently; the full V1.7 dispatcher regression suite must be run in the user's complete working project where those two folders are available.
