"""V1.6.2 adapters connecting formula traces to the original V1.0-V1.6 engines."""
from .legacy_adapters import (
    EngineExecution, run_v10_ideal_gas_pressure, run_v10_temperature_from_pressure,
    run_v10_sensible_heat, run_v10_temperature_after_heat, run_v10_transient_step,
    run_v10_pressure_limit, run_v11_gas_pressure, run_v12_gas_pressure, run_v12_hydrostatic,
    run_v12_darcy_weisbach, run_v12_hazen_williams, run_v12_pressure_conversion,
    run_v12_gauge_to_absolute, run_v12_absolute_to_gauge, run_v13_sensible_heat, run_v13_heat_transfer,
    run_v13_thermal_energy_balance, run_v13_lumped_transient, run_v13_euler_step,
    run_v14_process_screening, run_v15_benchmark,
    run_v16_integrated_analysis,
)

__all__ = [name for name in globals() if name.startswith('run_')] + ['EngineExecution']
