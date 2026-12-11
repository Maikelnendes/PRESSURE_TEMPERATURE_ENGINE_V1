import unittest
from v1_8_5 import MixtureComponent, calculate_pr_mixture
M = MixtureComponent("Methane", .8, 190.56, 4.5992, .011, .016043)
E = MixtureComponent("Ethane", .2, 305.32, 4.872, .099, .03007)
class TestMixture(unittest.TestCase):
    def test_result(self):
        r = calculate_pr_mixture([M,E], 2, 300)
        self.assertGreater(r["compressibility_factor_z"], 0)
        self.assertGreater(r["density_kg_m3"], 0)
    def test_sum(self):
        with self.assertRaises(ValueError): calculate_pr_mixture([M], 1, 300)
    def test_kij_symmetry(self):
        with self.assertRaises(ValueError): calculate_pr_mixture([M,E], 1, 300, [[0,.1],[0,0]])
    def test_kij_size(self):
        with self.assertRaises(ValueError): calculate_pr_mixture([M,E], 1, 300, [[0]])
    def test_pressure(self):
        with self.assertRaises(ValueError): calculate_pr_mixture([M,E], 0, 300)
    def test_pure_limit(self):
        c = MixtureComponent("Methane", 1, 190.56, 4.5992, .011, .016043)
        self.assertGreater(calculate_pr_mixture([c], 1, 300)["density_kg_m3"], 0)
if __name__ == "__main__": unittest.main()
