import math

def lumped_temperature_after_time(initial_temperature_k, ambient_temperature_k,
                                  ua_w_k, thermal_capacitance_j_k, duration_s,
                                  heat_input_w=0.0):
    """Analytical C*dT/dt = P - UA*(T - Tamb), with constant parameters."""
    if initial_temperature_k <= 0 or ambient_temperature_k <= 0 or ua_w_k <= 0 or thermal_capacitance_j_k <= 0 or duration_s < 0:
        raise ValueError("Temperatures, UA and C must be > 0; duration >= 0.")
    equilibrium = ambient_temperature_k + heat_input_w / ua_w_k
    tau = thermal_capacitance_j_k / ua_w_k
    final_t = equilibrium + (initial_temperature_k - equilibrium) * math.exp(-duration_s / tau)
    if final_t <= 0:
        raise ValueError("Predicted temperature <= 0 K.")
    return {"equilibrium_temperature_k": equilibrium, "time_constant_s": tau,
            "final_temperature_k": final_t, "temperature_change_k": final_t - initial_temperature_k,
            "calculation_trace": [
                "C*dT/dt = P - UA*(T - Tamb)",
                "T_equilibrium = Tamb + P/UA",
                f"T_equilibrium = {equilibrium:.6g} K",
                "tau = C/UA", f"tau = {tau:.6g} s",
                "T(t) = T_equilibrium + (T0 - T_equilibrium)*exp(-t/tau)",
                f"T({duration_s:.6g} s) = {final_t:.6g} K"]}

def explicit_euler_step(current_temperature_k, ambient_temperature_k, ua_w_k,
                        thermal_capacitance_j_k, heat_input_w, time_step_s):
    if current_temperature_k <= 0 or ambient_temperature_k <= 0 or ua_w_k < 0 or thermal_capacitance_j_k <= 0 or time_step_s <= 0:
        raise ValueError("Temperatures and C/dt must be > 0; UA >= 0.")
    rate = (heat_input_w - ua_w_k * (current_temperature_k - ambient_temperature_k)) / thermal_capacitance_j_k
    result = current_temperature_k + rate * time_step_s
    if result <= 0:
        raise ValueError("Euler step predicts temperature <= 0 K.")
    return result
