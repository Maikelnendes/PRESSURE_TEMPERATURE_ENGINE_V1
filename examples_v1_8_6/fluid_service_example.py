from v1_8_5 import MixtureComponent
from v1_8_6 import calculate_fluid_properties
gas = MixtureComponent("Methane", 1.0, 190.56, 4.5992, .011, .016043)
print(calculate_fluid_properties({"fluid_type":"gas_mixture_pr", "components":[gas],
                                  "pressure_mpa":1.0, "temperature_k":300.0}))
