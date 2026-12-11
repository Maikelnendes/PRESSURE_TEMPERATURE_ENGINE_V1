from v1_8_5 import MixtureComponent, calculate_pr_mixture
gas = [MixtureComponent("Methane",.8,190.56,4.5992,.011,.016043),
       MixtureComponent("Ethane",.2,305.32,4.872,.099,.03007)]
print(calculate_pr_mixture(gas, 2.0, 300.0, [[0,0],[0,0]]))
