def sensible_heat(mass_kg, specific_heat_j_kg_k, initial_temperature_k, final_temperature_k):
    if mass_kg < 0 or specific_heat_j_kg_k <= 0 or initial_temperature_k <= 0 or final_temperature_k <= 0:
        raise ValueError("Mass must be >= 0; cp and temperatures must be > 0.")
    return mass_kg * specific_heat_j_kg_k * (final_temperature_k - initial_temperature_k)

def heat_transfer_rate(heat_transfer_coefficient_w_m2_k, area_m2, temperature_difference_k):
    if heat_transfer_coefficient_w_m2_k < 0 or area_m2 < 0:
        raise ValueError("U and area must be >= 0.")
    return heat_transfer_coefficient_w_m2_k * area_m2 * temperature_difference_k

def thermal_energy_balance(mass_kg, specific_heat_j_kg_k, initial_temperature_k,
                           heat_input_w, heat_loss_w, duration_s):
    if mass_kg <= 0 or specific_heat_j_kg_k <= 0 or initial_temperature_k <= 0 or duration_s < 0:
        raise ValueError("Mass, cp, initial temperature must be > 0; duration >= 0.")
    net_power = heat_input_w - heat_loss_w
    energy = net_power * duration_s
    final_t = initial_temperature_k + energy / (mass_kg * specific_heat_j_kg_k)
    if final_t <= 0:
        raise ValueError("Predicted temperature <= 0 K; review inputs/model.")
    return {"net_heat_rate_w": net_power, "net_energy_j": energy,
            "temperature_change_k": final_t - initial_temperature_k,
            "final_temperature_k": final_t,
            "calculation_trace": [
                "Q_net = (Q_dot_in - Q_dot_loss) * time",
                f"Q_net = ({heat_input_w:.6g} - {heat_loss_w:.6g}) * {duration_s:.6g} = {energy:.6g} J",
                "T_final = T_initial + Q_net / (m * cp)",
                f"T_final = {final_t:.6g} K"]}
