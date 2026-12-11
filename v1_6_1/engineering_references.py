"""Method applicability notes from the supplied V1.0-V1.6 source/README files."""
REFERENCES = {
'Darcy-Weisbach': 'V1.2 implementation: steady, single-phase, incompressible pipe flow; transitional Reynolds range 2300 <= Re < 4000 is rejected.',
'Hazen-Williams': 'V1.2 implementation: empirical approximation for water in full, pressurized pipes; not for general gas, steam or arbitrary fluids.',
'Real gas': 'V1.1/V1.2 implementation uses user-supplied constant compressibility factor Z; it does not solve a full equation of state.',
'Lumped thermal': 'V1.0/V1.3 implementation uses lumped thermal capacity and simplified constant-property/constant-rate assumptions.',
'Process screening': 'V1.4 compares entered pressure and temperature with user-entered limits; NORMAL is not proof of safe operation or code compliance.',
'Benchmark': 'V1.5 compares a calculated value to a supplied reference value with absolute/relative tolerances; benchmark PASS does not validate a complete plant model.',
'Integration': 'V1.6 orchestration combines adapter outputs. The supplied demo adapters are separate demonstration calculations, not a fully coupled physical process model.'
}
