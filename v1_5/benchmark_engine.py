"""Independent analytical benchmark and tolerance evaluation utilities.

This package checks a supplied calculation result against a documented reference
value. It does not certify the underlying model or replace code compliance review.
"""
from dataclasses import dataclass
from math import isfinite

@dataclass(frozen=True)
class BenchmarkCase:
    case_id: str
    description: str
    calculated_value: float
    reference_value: float
    absolute_tolerance: float = 1e-9
    relative_tolerance: float = 1e-6
    unit: str = ""

@dataclass(frozen=True)
class BenchmarkResult:
    case_id: str
    description: str
    calculated_value: float
    reference_value: float
    absolute_error: float
    relative_error: float
    allowed_error: float
    passed: bool
    unit: str

def _finite(name, value):
    if isinstance(value, bool) or not isinstance(value, (int, float)) or not isfinite(value):
        raise ValueError(f"{name} must be a finite number.")

def run_benchmark(case: BenchmarkCase) -> BenchmarkResult:
    if not case.case_id.strip():
        raise ValueError("case_id cannot be empty.")
    for name in ("calculated_value", "reference_value", "absolute_tolerance", "relative_tolerance"):
        _finite(name, getattr(case, name))
    if case.absolute_tolerance < 0 or case.relative_tolerance < 0:
        raise ValueError("Tolerances cannot be negative.")

    error = abs(case.calculated_value - case.reference_value)
    scale = abs(case.reference_value)
    relative_error = error / scale if scale > 0 else (0.0 if error == 0 else float("inf"))
    allowed = max(case.absolute_tolerance, case.relative_tolerance * scale)
    return BenchmarkResult(
        case_id=case.case_id,
        description=case.description,
        calculated_value=float(case.calculated_value),
        reference_value=float(case.reference_value),
        absolute_error=error,
        relative_error=relative_error,
        allowed_error=allowed,
        passed=error <= allowed,
        unit=case.unit,
    )

def run_benchmark_suite(cases):
    results = [run_benchmark(case) for case in cases]
    return {
        "total": len(results),
        "passed": sum(1 for result in results if result.passed),
        "failed": sum(1 for result in results if not result.passed),
        "results": results,
    }

def format_benchmark_report(suite):
    lines = [
        "ENGINEERING BENCHMARK REPORT",
        f"Total cases: {suite['total']}",
        f"Passed: {suite['passed']}",
        f"Failed: {suite['failed']}",
        "",
    ]
    for item in suite["results"]:
        status = "PASS" if item.passed else "FAIL"
        lines.append(f"[{status}] {item.case_id} - {item.description}")
        lines.append(f"  Calculated: {item.calculated_value:.10g} {item.unit}".rstrip())
        lines.append(f"  Reference : {item.reference_value:.10g} {item.unit}".rstrip())
        lines.append(f"  Abs error : {item.absolute_error:.6g}; allowed: {item.allowed_error:.6g}")
    return "\n".join(lines)
