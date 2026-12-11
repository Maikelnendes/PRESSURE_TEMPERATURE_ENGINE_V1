"""Small explicit unit conversions used by the V1.0 examples."""
def celsius_to_kelvin(temp_c: float) -> float:
    return temp_c + 273.15

def kelvin_to_celsius(temp_k: float) -> float:
    if temp_k < 0:
        raise ValueError("Kelvin temperature cannot be negative.")
    return temp_k - 273.15

def bar_to_pa(pressure_bar: float) -> float:
    return pressure_bar * 100000.0

def pa_to_bar(pressure_pa: float) -> float:
    return pressure_pa / 100000.0
