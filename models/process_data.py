from dataclasses import dataclass

@dataclass(frozen=True)
class ProcessState:
    mass_kg: float
    volume_m3: float
    temperature_k: float
    pressure_absolute_pa: float
