"""Common engineering variable descriptions used by GUI labels/help panels."""
VARIABLES = {
'm':'Mass of fluid/body (kg).','R_specific':'Specific gas constant (J/(kg K)).','Z':'Compressibility factor (dimensionless; user-supplied in V1.1 real-gas model).','T':'Absolute temperature (K).','V':'Volume (m3).','P_abs':'Absolute pressure (Pa).','rho':'Fluid density (kg/m3).','g':'Gravitational acceleration (m/s2).','h':'Vertical liquid column height (m).','v':'Mean flow velocity (m/s).','D':'Internal pipe diameter (m).','L':'Pipe length (m).','mu':'Dynamic viscosity (Pa s).','f':'Darcy friction factor (dimensionless).','K':'Minor-loss coefficient (dimensionless).','Q':'Heat/volumetric flow depending on context; inspect formula metadata and units.','cp':'Specific heat capacity (J/(kg K)).','U':'Overall heat-transfer coefficient (W/(m2 K)).','A':'Heat-transfer area (m2).','tau':'Thermal time constant (s).','C':'Thermal capacitance (J/K).','UA':'Overall conductance (W/K).'}

def describe_variable(symbol: str) -> str:
    return VARIABLES.get(symbol, 'Variable description not registered; see source calculation function.')
