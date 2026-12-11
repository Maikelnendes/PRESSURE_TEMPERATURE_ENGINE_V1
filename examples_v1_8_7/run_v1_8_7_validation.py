
import sys
from pathlib import Path
from pprint import pprint

# Add project root to Python module search path
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT))

from v1_8_7 import run_regression_benchmarks


if __name__ == "__main__":
    report = run_regression_benchmarks()

    print("\n========== V1.8.7 BENCHMARK REPORT ==========\n")
    pprint(report, sort_dicts=False)

    print("\n=============================================")
    print("PASSED :", report["passed"])
    print("TOTAL  :", report["total"])
    print("STATUS :", report["status"])
