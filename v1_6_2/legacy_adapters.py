"""Verified adapters for the public calculation functions in V1.0-V1.6.

Each adapter calls the original engine first, then packages the returned value
and actual inputs into the V1.6.1 structured trace. Trace formatting never
recalculates the engineering result.
"""
from dataclasses import dataclass
from typing import Any

from v1_6_1.calculation_trace import CalculationTrace, build_trace


@dataclass(frozen=True)
class EngineExecution:
    engine_result: Any
    trace: CalculationTrace

    def to_dict(self) -> dict:
        result = self.engine_result
        if hasattr(result, '__dataclass_fields__'):
            from dataclasses import asdict
            result = asdict(result)
        elif isinstance(result, dict):
            result = dict(result)
        return {'engine_result': result, 'trace': self.trace.to_dict()}


def _execution(formula_id, result, *, inputs, substitution, steps, value, status='CALCULATED'):
    trace = build_trace(formula_id, inputs=inputs, substitution=substitution,
                        steps=steps, result_value=value, status=status)
    return EngineExecution(result, trace)


def run_v10_ideal_gas_pressure(mass_kg, specific_gas_constant_j_kg_k, volume_m3,
                               temperature_k, atmospheric_pressure_pa=101325.0):
    from core.pressure_engine import ideal_gas_pressure
    result = ideal_gas_pressure(mass_kg, specific_gas_constant_j_kg_k, volume_m3,
                                temperature_k, atmospheric_pressure_pa)
    p = result.pressure_pa
    return _execution('P001', result,
        inputs={'mass_kg': f'{mass_kg} kg', 'R_specific': f'{specific_gas_constant_j_kg_k} J/(kg K)',
                'volume_m3': f'{volume_m3} m3', 'temperature_k': f'{temperature_k} K'},
        substitution=f'P = ({mass_kg} * {specific_gas_constant_j_kg_k} * {temperature_k}) / {volume_m3}',
        steps=[f'Numerator = {mass_kg} * {specific_gas_constant_j_kg_k} * {temperature_k} = {mass_kg*specific_gas_constant_j_kg_k*temperature_k:.10g}',
               f'P_abs = {mass_kg*specific_gas_constant_j_kg_k*temperature_k:.10g} / {volume_m3} = {p:.10g} Pa'], value=p)


def run_v10_temperature_from_pressure(pressure_absolute_pa, mass_kg,
                                      specific_gas_constant_j_kg_k, volume_m3):
    from core.pressure_engine import temperature_from_ideal_gas
    result = temperature_from_ideal_gas(pressure_absolute_pa, mass_kg,
                                        specific_gas_constant_j_kg_k, volume_m3)
    numerator = pressure_absolute_pa * volume_m3
    denominator = mass_kg * specific_gas_constant_j_kg_k
    return _execution('P002', result,
        inputs={'pressure_absolute_pa': f'{pressure_absolute_pa} Pa(a)', 'volume_m3': f'{volume_m3} m3',
                'mass_kg': f'{mass_kg} kg', 'R_specific': f'{specific_gas_constant_j_kg_k} J/(kg K)'},
        substitution=f'T = ({pressure_absolute_pa} * {volume_m3}) / ({mass_kg} * {specific_gas_constant_j_kg_k})',
        steps=[f'Numerator = {numerator:.10g} Pa m3', f'Denominator = {denominator:.10g} J/K', f'T = {result:.10g} K'], value=result)


def run_v10_sensible_heat(mass_kg, specific_heat_j_kg_k, temperature_change_k):
    from core.temperature_engine import sensible_heat
    result = sensible_heat(mass_kg, specific_heat_j_kg_k, temperature_change_k)
    return _execution('T001', result,
        inputs={'mass_kg': f'{mass_kg} kg', 'specific_heat': f'{specific_heat_j_kg_k} J/(kg K)', 'delta_T': f'{temperature_change_k} K'},
        substitution=f'Q = {mass_kg} * {specific_heat_j_kg_k} * {temperature_change_k}',
        steps=[f'm * cp = {mass_kg*specific_heat_j_kg_k:.10g} J/K', f'Q = {result:.10g} J'], value=result)


def run_v10_temperature_after_heat(mass_kg, specific_heat_j_kg_k, initial_temperature_k, net_heat_j):
    from core.temperature_engine import temperature_after_heat
    result = temperature_after_heat(mass_kg, specific_heat_j_kg_k, initial_temperature_k, net_heat_j)
    return _execution('T002', result,
        inputs={'mass_kg': f'{mass_kg} kg', 'specific_heat': f'{specific_heat_j_kg_k} J/(kg K)',
                'initial_temperature': f'{initial_temperature_k} K', 'net_heat': f'{net_heat_j} J'},
        substitution=f'T_final = {initial_temperature_k} + {net_heat_j}/({mass_kg}*{specific_heat_j_kg_k})',
        steps=[f'delta_T = {net_heat_j}/({mass_kg*specific_heat_j_kg_k:.10g}) = {result.temperature_change_k:.10g} K',
               f'T_final = {initial_temperature_k} + {result.temperature_change_k:.10g} = {result.final_temperature_k:.10g} K'], value=result.final_temperature_k)


def run_v10_transient_step(mass_kg, specific_heat_j_kg_k, temperature_k,
                           heat_input_w, heat_loss_w, time_step_s):
    from core.temperature_engine import transient_temperature_step
    result = transient_temperature_step(mass_kg, specific_heat_j_kg_k, temperature_k,
                                        heat_input_w, heat_loss_w, time_step_s)
    qnet = (heat_input_w-heat_loss_w)*time_step_s
    return _execution('T003', result,
        inputs={'mass': f'{mass_kg} kg', 'cp': f'{specific_heat_j_kg_k} J/(kg K)', 'T_current': f'{temperature_k} K',
                'Qin': f'{heat_input_w} W', 'Qloss': f'{heat_loss_w} W', 'dt': f'{time_step_s} s'},
        substitution=f'T_next = {temperature_k} + [({heat_input_w}-{heat_loss_w})*{time_step_s}]/({mass_kg}*{specific_heat_j_kg_k})',
        steps=[f'Q_net = ({heat_input_w}-{heat_loss_w})*{time_step_s} = {qnet:.10g} J',
               f'delta_T = {qnet:.10g}/({mass_kg*specific_heat_j_kg_k:.10g}) = {result.temperature_change_k:.10g} K',
               f'T_next = {result.final_temperature_k:.10g} K'], value=result.final_temperature_k)


def run_v10_pressure_limit(parameter, value, design_limit, warning_fraction=0.90):
    from core.safety_engine import check_upper_limit
    result = check_upper_limit(parameter, value, design_limit, warning_fraction)
    return _execution('S001', result,
        inputs={'parameter': parameter, 'value': value, 'design_limit': design_limit, 'warning_fraction': warning_fraction},
        substitution=f'utilization = {value}/{design_limit}',
        steps=[f'Utilization = {result.utilization:.10g}', f'Status = {result.status}'],
        value=result.utilization, status='PASS' if result.status == 'NORMAL' else ('WARNING' if result.status == 'WARNING' else 'FAIL'))


def run_v11_gas_pressure(fluid, mass_kg, volume_m3, temperature_k):
    from v1_1.fluid_property_engine import calculate_gas_pressure
    result = calculate_gas_pressure(fluid, mass_kg, volume_m3, temperature_k)
    z = 1.0 if fluid.model == 'ideal_gas' else float(fluid.compressibility_factor_z)
    r = float(fluid.specific_gas_constant_j_kg_k)
    p = result.pressure_absolute_pa
    return _execution('P003', result,
        inputs={'fluid': fluid.name, 'model': fluid.model, 'mass': f'{mass_kg} kg', 'Z': z,
                'R_specific': f'{r} J/(kg K)', 'temperature': f'{temperature_k} K', 'volume': f'{volume_m3} m3'},
        substitution=f'P_abs = ({mass_kg}*{z}*{r}*{temperature_k})/{volume_m3}',
        steps=[f'Z used by engine = {z:.10g} ({"fixed ideal-gas value" if fluid.model == "ideal_gas" else "user-supplied constant"})',
               f'P_abs = {p:.10g} Pa'], value=p)


def run_v12_gas_pressure(mass_kg, gas_constant_j_kg_k, temperature_k, volume_m3, compressibility_z=None):
    """Call V1.2 ideal- or constant-Z real-gas pressure facade."""
    from v1_2.pressure_engine import ideal_gas_pressure, real_gas_pressure
    if compressibility_z is None:
        result = ideal_gas_pressure(mass_kg, gas_constant_j_kg_k, temperature_k, volume_m3)
        formula_id = 'P001'
        equation = f'P = ({mass_kg}*{gas_constant_j_kg_k}*{temperature_k})/{volume_m3}'
        inputs = {'model': 'ideal_gas', 'mass': f'{mass_kg} kg', 'R': f'{gas_constant_j_kg_k} J/(kg K)',
                  'temperature': f'{temperature_k} K', 'volume': f'{volume_m3} m3'}
    else:
        result = real_gas_pressure(mass_kg, compressibility_z, gas_constant_j_kg_k, temperature_k, volume_m3)
        formula_id = 'P003'
        equation = f'P = ({mass_kg}*{compressibility_z}*{gas_constant_j_kg_k}*{temperature_k})/{volume_m3}'
        inputs = {'model': 'real_gas_constant_Z', 'mass': f'{mass_kg} kg', 'Z': compressibility_z,
                  'R': f'{gas_constant_j_kg_k} J/(kg K)', 'temperature': f'{temperature_k} K', 'volume': f'{volume_m3} m3'}
    return _execution(formula_id, result, inputs=inputs, substitution=equation,
                      steps=[f'Pressure returned by V1.2 engine = {result:.10g} Pa(a)'], value=result)


def run_v12_hydrostatic(rho_kg_m3, height_m, gravity_m_s2=9.80665, surface_pressure_abs_pa=None):
    from v1_2.hydrostatic import hydrostatic_pressure, hydrostatic_absolute_pressure
    increment = hydrostatic_pressure(rho_kg_m3, height_m, gravity_m_s2)
    if surface_pressure_abs_pa is None:
        result, value, fid = increment, increment, 'P004'
        inputs = {'density': f'{rho_kg_m3} kg/m3', 'height': f'{height_m} m', 'gravity': f'{gravity_m_s2} m/s2'}
        sub = f'delta_P = {rho_kg_m3}*{gravity_m_s2}*{height_m}'
        steps = [f'delta_P = {increment:.10g} Pa']
    else:
        result = hydrostatic_absolute_pressure(surface_pressure_abs_pa, rho_kg_m3, height_m, gravity_m_s2)
        value, fid = result, 'P005'
        inputs = {'surface_pressure_absolute': f'{surface_pressure_abs_pa} Pa(a)', 'density': f'{rho_kg_m3} kg/m3',
                  'height': f'{height_m} m', 'gravity': f'{gravity_m_s2} m/s2'}
        sub = f'P_bottom = {surface_pressure_abs_pa} + ({rho_kg_m3}*{gravity_m_s2}*{height_m})'
        steps = [f'hydrostatic increment = {increment:.10g} Pa', f'P_bottom_abs = {result:.10g} Pa']
    return _execution(fid, result, inputs=inputs, substitution=sub, steps=steps, value=value)


def run_v12_darcy_weisbach(rho_kg_m3, velocity_m_s, diameter_m, length_m,
                           dynamic_viscosity_pa_s, roughness_m=0.0, minor_loss_k=0.0):
    from v1_2.darcy_weisbach import calculate_darcy_weisbach
    result = calculate_darcy_weisbach(rho_kg_m3, velocity_m_s, diameter_m, length_m,
                                      dynamic_viscosity_pa_s, roughness_m, minor_loss_k)
    re, f = result['reynolds'], result['darcy_friction_factor']
    return _execution('P008', result,
        inputs={'rho': f'{rho_kg_m3} kg/m3', 'velocity': f'{velocity_m_s} m/s', 'diameter': f'{diameter_m} m',
                'length': f'{length_m} m', 'dynamic_viscosity': f'{dynamic_viscosity_pa_s} Pa s',
                'roughness': f'{roughness_m} m', 'minor_loss_K': minor_loss_k},
        substitution=f'delta_P_total = {result["friction_loss_pa"]:.10g} + {result["minor_loss_pa"]:.10g}',
        steps=[f'Re = rho*v*D/mu = {re:.10g}', f'Darcy friction factor f = {f:.10g} ({result["friction_method"]})',
               f'Friction loss = {result["friction_loss_pa"]:.10g} Pa',
               f'Minor loss = {result["minor_loss_pa"]:.10g} Pa',
               f'Total pressure drop = {result["total_pressure_drop_pa"]:.10g} Pa'],
        value=result['total_pressure_drop_pa'])


def run_v12_hazen_williams(flow_m3_s, diameter_m, length_m, c_factor=130.0,
                           water_density_kg_m3=998.2, gravity_m_s2=9.80665):
    from v1_2.hazen_williams import calculate_hazen_williams
    result = calculate_hazen_williams(flow_m3_s, diameter_m, length_m, c_factor,
                                      water_density_kg_m3, gravity_m_s2)
    return _execution('P010', result,
        inputs={'flow': f'{flow_m3_s} m3/s', 'diameter': f'{diameter_m} m', 'length': f'{length_m} m',
                'C': c_factor, 'water_density': f'{water_density_kg_m3} kg/m3', 'gravity': f'{gravity_m_s2} m/s2'},
        substitution=f'delta_P = {water_density_kg_m3}*{gravity_m_s2}*{result["head_loss_m"]:.10g}',
        steps=[f'Hazen-Williams head loss = {result["head_loss_m"]:.10g} m',
               f'Equivalent pressure drop = {result["pressure_drop_pa"]:.10g} Pa', result['limitation']],
        value=result['pressure_drop_pa'])


def run_v12_pressure_conversion(value, from_unit, to_unit):
    from v1_2.pressure_units import convert_pressure
    result = convert_pressure(value, from_unit, to_unit)
    return _execution('P011', result,
        inputs={'value': value, 'from_unit': from_unit, 'to_unit': to_unit},
        substitution=f'{value} {from_unit} * factor({from_unit}) / factor({to_unit})',
        steps=[f'Converted pressure = {result:.10g} {to_unit}'], value=result)


def run_v12_gauge_to_absolute(gauge_pressure_pa, atmospheric_pressure_pa=101325.0):
    from v1_2.pressure_units import gauge_to_absolute
    result = gauge_to_absolute(gauge_pressure_pa, atmospheric_pressure_pa)
    return _execution('P012', result,
        inputs={'gauge_pressure': f'{gauge_pressure_pa} Pa(g)', 'atmospheric_pressure': f'{atmospheric_pressure_pa} Pa'},
        substitution=f'P_abs = {gauge_pressure_pa} + {atmospheric_pressure_pa}',
        steps=[f'P_abs = {result:.10g} Pa(a)'], value=result)


def run_v12_absolute_to_gauge(absolute_pressure_pa, atmospheric_pressure_pa=101325.0):
    from v1_2.pressure_units import absolute_to_gauge
    result = absolute_to_gauge(absolute_pressure_pa, atmospheric_pressure_pa)
    return _execution('P013', result,
        inputs={'absolute_pressure': f'{absolute_pressure_pa} Pa(a)', 'atmospheric_pressure': f'{atmospheric_pressure_pa} Pa'},
        substitution=f'P_gauge = {absolute_pressure_pa} - {atmospheric_pressure_pa}',
        steps=[f'P_gauge = {result:.10g} Pa(g)'], value=result)


def run_v13_sensible_heat(mass_kg, specific_heat_j_kg_k, initial_temperature_k, final_temperature_k):
    from v1_3.thermal_calculations import sensible_heat
    result = sensible_heat(mass_kg, specific_heat_j_kg_k, initial_temperature_k, final_temperature_k)
    delta_t = final_temperature_k - initial_temperature_k
    return _execution('T001', result,
        inputs={'mass': f'{mass_kg} kg', 'cp': f'{specific_heat_j_kg_k} J/(kg K)',
                'T_initial': f'{initial_temperature_k} K', 'T_final': f'{final_temperature_k} K'},
        substitution=f'Q = {mass_kg}*{specific_heat_j_kg_k}*({final_temperature_k}-{initial_temperature_k})',
        steps=[f'delta_T = {delta_t:.10g} K', f'Q = {result:.10g} J'], value=result)


def run_v13_heat_transfer(heat_transfer_coefficient_w_m2_k, area_m2, temperature_difference_k):
    from v1_3.thermal_calculations import heat_transfer_rate
    result = heat_transfer_rate(heat_transfer_coefficient_w_m2_k, area_m2, temperature_difference_k)
    return _execution('T004', result,
        inputs={'U': f'{heat_transfer_coefficient_w_m2_k} W/(m2 K)', 'area': f'{area_m2} m2', 'delta_T': f'{temperature_difference_k} K'},
        substitution=f'Q_dot = {heat_transfer_coefficient_w_m2_k}*{area_m2}*{temperature_difference_k}',
        steps=[f'Heat-transfer rate = {result:.10g} W'], value=result)


def run_v13_thermal_energy_balance(mass_kg, specific_heat_j_kg_k, initial_temperature_k,
                                  heat_input_w, heat_loss_w, duration_s):
    from v1_3.thermal_calculations import thermal_energy_balance
    result = thermal_energy_balance(mass_kg, specific_heat_j_kg_k, initial_temperature_k,
                                    heat_input_w, heat_loss_w, duration_s)
    return _execution('T005', result,
        inputs={'mass': f'{mass_kg} kg', 'cp': f'{specific_heat_j_kg_k} J/(kg K)', 'T_initial': f'{initial_temperature_k} K',
                'heat_input': f'{heat_input_w} W', 'heat_loss': f'{heat_loss_w} W', 'duration': f'{duration_s} s'},
        substitution=f'T_final = {initial_temperature_k} + [({heat_input_w}-{heat_loss_w})*{duration_s}]/({mass_kg}*{specific_heat_j_kg_k})',
        steps=list(result['calculation_trace']), value=result['final_temperature_k'])


def run_v13_lumped_transient(initial_temperature_k, ambient_temperature_k, ua_w_k,
                             thermal_capacitance_j_k, duration_s, heat_input_w=0.0):
    from v1_3.transient_engine import lumped_temperature_after_time
    result = lumped_temperature_after_time(initial_temperature_k, ambient_temperature_k, ua_w_k,
                                           thermal_capacitance_j_k, duration_s, heat_input_w)
    return _execution('T006', result,
        inputs={'T_initial': f'{initial_temperature_k} K', 'T_ambient': f'{ambient_temperature_k} K',
                'UA': f'{ua_w_k} W/K', 'C': f'{thermal_capacitance_j_k} J/K',
                'duration': f'{duration_s} s', 'heat_input': f'{heat_input_w} W'},
        substitution=f'T(t) = T_eq + (T0-T_eq)*exp(-t/tau); t={duration_s}',
        steps=list(result['calculation_trace']), value=result['final_temperature_k'])


def run_v13_euler_step(current_temperature_k, ambient_temperature_k, ua_w_k,
                       thermal_capacitance_j_k, heat_input_w, time_step_s):
    from v1_3.transient_engine import explicit_euler_step
    result = explicit_euler_step(current_temperature_k, ambient_temperature_k, ua_w_k,
                                 thermal_capacitance_j_k, heat_input_w, time_step_s)
    rate = (heat_input_w-ua_w_k*(current_temperature_k-ambient_temperature_k))/thermal_capacitance_j_k
    return _execution('T003', result,
        inputs={'T_current': f'{current_temperature_k} K', 'T_ambient': f'{ambient_temperature_k} K',
                'UA': f'{ua_w_k} W/K', 'C': f'{thermal_capacitance_j_k} J/K',
                'heat_input': f'{heat_input_w} W', 'dt': f'{time_step_s} s'},
        substitution=f'T_next = {current_temperature_k} + [({heat_input_w}-{ua_w_k}*({current_temperature_k}-{ambient_temperature_k}))/{thermal_capacitance_j_k}]*{time_step_s}',
        steps=[f'dT/dt = {rate:.10g} K/s', f'T_next = {result:.10g} K'], value=result)


def run_v14_process_screening(data):
    from v1_4.process_analysis import analyze_process_state
    result = analyze_process_state(data)
    status = 'PASS' if result.within_all_limits else 'FAIL'
    return _execution('A001', result,
        inputs={'process_id': data.process_id, 'pressure': f'{data.pressure} MPa({data.pressure_basis})',
                'temperature': f'{data.temperature} K', 'pressure_limits': f'{data.pressure_min} to {data.pressure_max} MPa',
                'temperature_limits': f'{data.temperature_min} to {data.temperature_max} K'},
        substitution='Convert pressure input and limits to absolute Pa when gauge; compare pressure and temperature with entered ranges.',
        steps=list(result.calculation_trace), value=result.combined_status, status=status)


def run_v15_benchmark(case):
    from v1_5.benchmark_engine import run_benchmark
    result = run_benchmark(case)
    status = 'PASS' if result.passed else 'FAIL'
    return _execution('B001', result,
        inputs={'case_id': case.case_id, 'calculated': case.calculated_value, 'reference': case.reference_value,
                'absolute_tolerance': case.absolute_tolerance, 'relative_tolerance': case.relative_tolerance,
                'unit': case.unit},
        substitution=f'absolute_error = abs({case.calculated_value}-{case.reference_value})',
        steps=[f'Absolute error = {result.absolute_error:.10g}',
               f'Relative error = {result.relative_error:.10g}',
               f'Allowed error = {result.allowed_error:.10g}', f'Benchmark = {status}'],
        value=result.absolute_error, status=status)


def run_v16_integrated_analysis(data, pressure_calculator, temperature_calculator,
                                *, screening_function=None, benchmark_function=None):
    from v1_6.integrated_engine import run_integrated_analysis
    return run_integrated_analysis(data, pressure_calculator, temperature_calculator,
                                   screening_function=screening_function,
                                   benchmark_function=benchmark_function)
