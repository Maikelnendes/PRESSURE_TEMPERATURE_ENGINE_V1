from v1_8_1.steam_water_engine import calculate_water_steam_pt, calculate_saturated_state

cases = [
    ("Compressed liquid water", calculate_water_steam_pt(3.0, 300.0)),
    ("Superheated steam", calculate_water_steam_pt(1.0, 500.0)),
    ("Saturated vapor at 1 MPa", calculate_saturated_state(1.0, 1.0)),
]
print("=== V1.8.1 WATER / STEAM PROPERTIES ===")
for name, r in cases:
    print()
    print(name)
    print(f"Phase: {r.phase}")
    print(f"Density: {r.density_kg_m3:.6f} kg/m3")
    print(f"Enthalpy: {r.enthalpy_kj_kg:.6f} kJ/kg")
    print(f"Entropy: {r.entropy_kj_kg_k:.6f} kJ/(kg K)")
    print(f"Cp: {r.cp_kj_kg_k:.6f} kJ/(kg K)")
    print(f"Source: {r.source}")
