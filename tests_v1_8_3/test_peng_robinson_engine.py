import unittest
from v1_8_3.peng_robinson_engine import GasComponent, calculate_peng_robinson


METHANE = GasComponent(
    name="Methane",
    critical_temperature_k=190.564,
    critical_pressure_mpa=4.5992,
    acentric_factor=0.01142,
    molar_mass_kg_mol=0.016043,
)


class TestPengRobinsonEngine(unittest.TestCase):
    def test_methane_low_pressure_z_near_one(self):
        result = calculate_peng_robinson(METHANE, 0.1, 300.0)
        self.assertGreater(result.compressibility_factor, 0.9)
        self.assertLess(result.compressibility_factor, 1.1)
        self.assertGreater(result.density_kg_m3, 0.0)

    def test_methane_high_pressure_has_nonideal_behavior(self):
        result = calculate_peng_robinson(METHANE, 5.0, 300.0)
        self.assertNotAlmostEqual(result.compressibility_factor, 1.0, places=2)
        self.assertGreater(result.density_kg_m3, 0.0)

    def test_output_consistency(self):
        result = calculate_peng_robinson(METHANE, 1.0, 300.0)
        ideal_density = (1.0e6 * METHANE.molar_mass_kg_mol) / (8.31446261815324 * 300.0)
        self.assertAlmostEqual(
            result.density_kg_m3,
            ideal_density / result.compressibility_factor,
            places=10,
        )

    def test_liquid_root_selection(self):
        result = calculate_peng_robinson(METHANE, 4.0, 160.0, phase="liquid")
        self.assertEqual(result.phase_selection, "liquid")
        self.assertAlmostEqual(result.compressibility_factor, min(result.compressibility_roots))

    def test_invalid_pressure(self):
        with self.assertRaises(ValueError):
            calculate_peng_robinson(METHANE, 0.0, 300.0)

    def test_invalid_temperature(self):
        with self.assertRaises(ValueError):
            calculate_peng_robinson(METHANE, 1.0, -10.0)

    def test_invalid_phase(self):
        with self.assertRaises(ValueError):
            calculate_peng_robinson(METHANE, 1.0, 300.0, phase="stable")

    def test_invalid_component(self):
        with self.assertRaises(ValueError):
            bad = GasComponent("Bad", 0, 4.0, 0.01, 0.016)
            calculate_peng_robinson(bad, 1.0, 300.0)


if __name__ == "__main__":
    unittest.main()
