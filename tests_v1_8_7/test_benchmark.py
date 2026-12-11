import unittest

from v1_8_7 import run_regression_benchmarks


class TestBenchmarks(unittest.TestCase):
    def test_regression_benchmarks(self):
        report = run_regression_benchmarks()
        self.assertEqual(report["total"], 4)
        self.assertEqual(report["passed"], 4)
        self.assertEqual(report["status"], "PASS")


if __name__ == "__main__":
    unittest.main()
