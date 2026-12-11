"""Demonstration of recording a real result from the V1.0 pressure engine."""
from core.pressure_engine import ideal_gas_pressure
from v1_6_1.calculation_trace import build_trace

def main():
    args = dict(mass_kg=2.0, specific_gas_constant_j_kg_k=287.0, volume_m3=0.5, temperature_k=300.0)
    result = ideal_gas_pressure(**args)
    trace = build_trace('P001', inputs={
        'mass_kg': f"{args['mass_kg']} kg",
        'R_specific': f"{args['specific_gas_constant_j_kg_k']} J/(kg K)",
        'temperature': f"{args['temperature_k']} K",
        'volume': f"{args['volume_m3']} m3",
    }, substitution='P = (2.0 * 287.0 * 300.0) / 0.5',
       steps=['Numerator = 2.0 * 287.0 * 300.0 = 172200',
              'Pressure = 172200 / 0.5 = 344400 Pa'],
       result_value=result.pressure_pa)
    print(trace.to_text())
if __name__ == '__main__': main()
