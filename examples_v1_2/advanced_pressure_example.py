from v1_2.pressure_engine import (
    real_gas_pressure, hydrostatic_pressure,
    calculate_darcy_weisbach, calculate_hazen_williams,
    convert_pressure, gauge_to_absolute,
)

def main():
    print("=== V1.2 ADVANCED PRESSURE ENGINE ===")
    p_gas = real_gas_pressure(2.0, 0.95, 287.0, 300.0, 0.5)
    print(f"Real-gas pressure (simplified constant-Z model): {convert_pressure(p_gas, 'Pa', 'bar'):.4f} bar(a)")

    p_hydro = hydrostatic_pressure(1000.0, 10.0)
    print(f"Hydrostatic pressure increment: {convert_pressure(p_hydro, 'Pa', 'bar'):.4f} bar")

    darcy = calculate_darcy_weisbach(
        rho_kg_m3=1000.0, velocity_m_s=1.0, diameter_m=0.1,
        length_m=100.0, dynamic_viscosity_pa_s=0.001,
        roughness_m=0.00015, minor_loss_k=2.0,
    )
    print(f"Darcy-Weisbach pressure drop: {convert_pressure(darcy['total_pressure_drop_pa'], 'Pa', 'kPa'):.4f} kPa")
    print("Darcy trace:")
    for line in darcy["calculation_trace"]:
        print("-", line)

    hazen = calculate_hazen_williams(0.01, 0.1, 100.0, 130.0)
    print(f"Hazen-Williams pressure drop: {convert_pressure(hazen['pressure_drop_pa'], 'Pa', 'kPa'):.4f} kPa")
    print("Hazen limitation:", hazen["limitation"])

    p_abs = gauge_to_absolute(200000.0)
    print(f"Gauge 2.000 bar(g) -> Absolute: {convert_pressure(p_abs, 'Pa', 'bar'):.4f} bar(a)")

if __name__ == "__main__":
    main()
