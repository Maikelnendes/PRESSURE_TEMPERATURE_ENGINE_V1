from v1_8_3.peng_robinson_engine import GasComponent, calculate_peng_robinson


if __name__ == "__main__":
    methane = GasComponent(
        name="Methane",
        critical_temperature_k=190.564,
        critical_pressure_mpa=4.5992,
        acentric_factor=0.01142,
        molar_mass_kg_mol=0.016043,
    )

    print("=== V1.8.3 PENG-ROBINSON REAL GAS EOS ===")
    for pressure in (0.1, 1.0, 5.0):
        result = calculate_peng_robinson(methane, pressure, 300.0)
        print()
        print(f"Methane at P={pressure:.3f} MPa, T=300.000 K")
        print(f"Reduced temperature (Tr): {result.reduced_temperature:.6f}")
        print(f"Reduced pressure (Pr): {result.reduced_pressure:.6f}")
        print(f"Compressibility factor (Z): {result.compressibility_factor:.8f}")
        print(f"Real gas density: {result.density_kg_m3:.6f} kg/m3")
        print(f"Molar volume: {result.molar_volume_m3_mol:.8e} m3/mol")
        print(f"Positive real Z roots: {result.compressibility_roots}")
