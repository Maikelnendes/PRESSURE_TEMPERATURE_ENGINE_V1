def check_temperature_limit(temperature_k, maximum_temperature_k, minimum_temperature_k=0.0):
    if temperature_k <= 0 or maximum_temperature_k <= 0 or minimum_temperature_k < 0 or minimum_temperature_k >= maximum_temperature_k:
        raise ValueError("Require T and Tmax > 0, Tmin >= 0, and Tmin < Tmax.")
    if temperature_k < minimum_temperature_k:
        status = "BELOW_MINIMUM"
    elif temperature_k > maximum_temperature_k:
        status = "ABOVE_MAXIMUM"
    else:
        status = "NORMAL"
    return {"status": status, "within_limits": status == "NORMAL",
            "temperature_k": temperature_k, "minimum_temperature_k": minimum_temperature_k,
            "maximum_temperature_k": maximum_temperature_k,
            "calculation_trace": [f"Check {minimum_temperature_k:.6g} K <= T <= {maximum_temperature_k:.6g} K",
                                  f"Temperature = {temperature_k:.6g} K", f"Status = {status}"]}
