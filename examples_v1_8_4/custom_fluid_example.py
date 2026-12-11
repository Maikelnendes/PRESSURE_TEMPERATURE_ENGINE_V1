from v1_8_4 import CustomFluid, save_fluid, load_fluid
fluid = CustomFluid("Methane Custom", 190.56, 4.5992, .011, .016043, "Reference source to be verified")
save_fluid(fluid, overwrite=True)
print(load_fluid(fluid.name))
