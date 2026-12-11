from v1_4 import ProcessAnalysisInput, analyze_process_state

def main():
    data = ProcessAnalysisInput(
        process_id="PROCESS-DEMO-01",
        pressure=1.25,              # MPa absolute
        temperature=365.0,          # K
        pressure_min=0.20,          # MPa absolute
        pressure_max=1.50,          # MPa absolute
        temperature_min=280.0,      # K
        temperature_max=380.0,     # K
        pressure_basis="absolute",
    )
    result = analyze_process_state(data)

    print("=== V1.4 PROCESS SYSTEM ANALYSIS ===")
    print(f"Process ID: {result.process_id}")
    print(f"Absolute pressure: {result.pressure_abs_pa / 1e6:.4f} MPa")
    print(f"Pressure status: {result.pressure_status}")
    print(f"Temperature status: {result.temperature_status}")
    print(f"Combined status: {result.combined_status}")
    print(f"Within all entered limits: {result.within_all_limits}")
    print("CALCULATION TRACE:")
    for line in result.calculation_trace:
        print(f"- {line}")

if __name__ == "__main__":
    main()
