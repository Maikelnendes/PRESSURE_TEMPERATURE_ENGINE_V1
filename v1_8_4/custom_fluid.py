from dataclasses import dataclass, asdict

@dataclass(frozen=True)
class CustomFluid:
    name: str
    critical_temperature_k: float
    critical_pressure_mpa: float
    acentric_factor: float
    molar_mass_kg_mol: float
    data_source: str
    notes: str = ""

    def to_dict(self):
        return asdict(self)

def validate_custom_fluid(fluid):
    if not isinstance(fluid, CustomFluid):
        return ["fluid must be a CustomFluid instance"]
    errors = []
    if not fluid.name or not fluid.name.strip(): errors.append("name is required")
    if fluid.critical_temperature_k <= 0: errors.append("critical_temperature_k must be > 0 K")
    if fluid.critical_pressure_mpa <= 0: errors.append("critical_pressure_mpa must be > 0 MPa")
    if fluid.molar_mass_kg_mol <= 0: errors.append("molar_mass_kg_mol must be > 0 kg/mol")
    if not -1 <= fluid.acentric_factor <= 2: errors.append("acentric_factor must be between -1 and 2")
    if not fluid.data_source or not fluid.data_source.strip(): errors.append("data_source is required")
    return errors

def to_gas_component(fluid):
    errors = validate_custom_fluid(fluid)
    if errors: raise ValueError("; ".join(errors))
    from v1_8_3.peng_robinson_engine import GasComponent
    return GasComponent(fluid.name, fluid.critical_temperature_k,
                        fluid.critical_pressure_mpa, fluid.acentric_factor,
                        fluid.molar_mass_kg_mol)
