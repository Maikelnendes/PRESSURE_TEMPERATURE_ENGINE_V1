from v1_3.temperature_engine import sensible_heat, heat_transfer_rate, thermal_energy_balance, lumped_temperature_after_time, check_temperature_limit

def main():
    print("=== V1.3 ADVANCED TEMPERATURE ENGINE ===")
    q=sensible_heat(2.0,4180.0,293.15,333.15)
    print(f"Sensible heat required: {q/1000:.2f} kJ")
    qdot=heat_transfer_rate(250.0,2.0,30.0)
    print(f"Heat-transfer rate: {qdot:.2f} W")
    bal=thermal_energy_balance(10.0,4180.0,300.0,5000.0,1000.0,60.0)
    print(f"Energy-balance final temperature: {bal['final_temperature_k']:.2f} K")
    for line in bal["calculation_trace"]: print("-",line)
    tr=lumped_temperature_after_time(400.0,300.0,100.0,10000.0,100.0)
    print(f"Transient cooling temperature: {tr['final_temperature_k']:.2f} K")
    print(f"Thermal time constant: {tr['time_constant_s']:.2f} s")
    safety=check_temperature_limit(tr["final_temperature_k"],380.0,280.0)
    print(f"Temperature safety screening: {safety['status']}")
    for line in safety["calculation_trace"]: print("-",line)

if __name__ == "__main__": main()
