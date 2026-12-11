from v1_8_2 import (
    calculate_saturation_by_pressure,
    calculate_saturation_by_temperature,
    calculate_mixture_by_quality,
    calculate_quality_from_enthalpy,
)


def show(label, result):
    print()
    print(label)
    print(f"Phase: {result.phase}")
    print(f"P: {result.pressure_mpa:.6f} MPa")
    print(f"T: {result.temperature_k:.3f} K")
    print(f"Density: {result.density_kg_m3:.6f} kg/m3")
    print(f"Enthalpy: {result.enthalpy_kj_kg:.6f} kJ/kg")
    print(f"Entropy: {result.entropy_kj_kg_k:.6f} kJ/(kg K)")
    print(f"Quality: {result.quality}")


if __name__ == "__main__":
    print("=== V1.8.2 WATER PROPERTIES ENHANCEMENT ===")
    sat = calculate_saturation_by_pressure(1.0)
    print()
    print(f"Saturation at 1 MPa: Tsat = {sat['saturation_temperature_k']:.3f} K")
    show("Saturated liquid", sat["saturated_liquid"])
    show("Saturated vapor", sat["saturated_vapor"])
    show("Two-phase mixture x=0.50", calculate_mixture_by_quality(1.0, 0.5))
    sat_t = calculate_saturation_by_temperature(453.0356)
    print()
    print(f"Saturation at 453.0356 K: Psat = {sat_t['saturation_pressure_mpa']:.6f} MPa")
    h_mix = 1000.0
    try:
        x = calculate_quality_from_enthalpy(1.0, h_mix)
        print(f"Quality at P=1 MPa and h={h_mix} kJ/kg: x={x:.6f}")
    except ValueError as exc:
        print(f"Quality calculation: {exc}")
