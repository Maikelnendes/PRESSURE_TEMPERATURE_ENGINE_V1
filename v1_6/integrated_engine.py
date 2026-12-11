"""Integrated orchestration layer for pressure-temperature process analysis.

V1.6 deliberately uses adapter callbacks for V1.0-V1.3 calculations because
those earlier modules may expose different function signatures. This avoids
guessing or silently changing their APIs. V1.4 screening and V1.5 benchmark
functions are loaded through their documented public interfaces by default.
"""
from dataclasses import dataclass, field
from math import isfinite
from typing import Callable, Dict, List, Optional, Any

@dataclass(frozen=True)
class CalculationOutput:
    value: float
    unit: str
    trace: List[str] = field(default_factory=list)

@dataclass(frozen=True)
class IntegratedProcessInput:
    process_id: str
    pressure_payload: Dict[str, Any]
    temperature_payload: Dict[str, Any]
    screening_input: Any
    benchmark_cases: Optional[List[Any]] = None

@dataclass(frozen=True)
class IntegratedProcessResult:
    process_id: str
    pressure_calculation: CalculationOutput
    temperature_calculation: CalculationOutput
    screening_result: Any
    benchmark_summary: Optional[Dict[str, Any]]
    overall_calculation_trace: List[str]

def _validate_output(name: str, output: CalculationOutput) -> None:
    if not isinstance(output, CalculationOutput):
        raise TypeError(f"{name} adapter must return CalculationOutput.")
    if isinstance(output.value, bool) or not isinstance(output.value, (int, float)) or not isfinite(output.value):
        raise ValueError(f"{name} adapter returned a non-finite numeric value.")
    if not isinstance(output.unit, str) or not output.unit.strip():
        raise ValueError(f"{name} adapter must provide a non-empty unit.")

def run_integrated_analysis(
    data: IntegratedProcessInput,
    pressure_calculator: Callable[[Dict[str, Any]], CalculationOutput],
    temperature_calculator: Callable[[Dict[str, Any]], CalculationOutput],
    *,
    screening_function: Optional[Callable[[Any], Any]] = None,
    benchmark_function: Optional[Callable[[List[Any]], Dict[str, Any]]] = None,
) -> IntegratedProcessResult:
    """Run injected P/T calculation adapters, screening, and optional benchmarks.

    Default screening uses v1_4.analyze_process_state.
    Default benchmark uses v1_5.run_benchmark_suite.
    Adapter outputs are reported with their declared units; no implicit
    conversion is performed between different pressure or temperature units.
    """
    if not data.process_id or not data.process_id.strip():
        raise ValueError("process_id cannot be empty.")
    if not callable(pressure_calculator) or not callable(temperature_calculator):
        raise TypeError("Pressure and temperature calculators must be callable.")

    p_out = pressure_calculator(dict(data.pressure_payload))
    t_out = temperature_calculator(dict(data.temperature_payload))
    _validate_output("pressure", p_out)
    _validate_output("temperature", t_out)

    if screening_function is None:
        from v1_4 import analyze_process_state
        screening_function = analyze_process_state
    screening = screening_function(data.screening_input)

    benchmark_summary = None
    if data.benchmark_cases is not None:
        if benchmark_function is None:
            from v1_5 import run_benchmark_suite
            benchmark_function = run_benchmark_suite
        benchmark_summary = benchmark_function(list(data.benchmark_cases))

    trace = [
        f"Integrated process ID: {data.process_id}",
        "Pressure calculation adapter executed.",
        f"Pressure result: {p_out.value:.10g} {p_out.unit}",
        *[f"Pressure trace: {line}" for line in p_out.trace],
        "Temperature calculation adapter executed.",
        f"Temperature result: {t_out.value:.10g} {t_out.unit}",
        *[f"Temperature trace: {line}" for line in t_out.trace],
        f"Process screening status: {getattr(screening, 'combined_status', 'RESULT_RETURNED')}",
    ]
    if benchmark_summary is not None:
        trace.append(
            "Benchmark summary: "
            f"{benchmark_summary.get('passed', 'N/A')} passed / "
            f"{benchmark_summary.get('failed', 'N/A')} failed"
        )
    trace.append("Integration note: output units are preserved as declared; no implicit unit conversion.")
    return IntegratedProcessResult(
        process_id=data.process_id,
        pressure_calculation=p_out,
        temperature_calculation=t_out,
        screening_result=screening,
        benchmark_summary=benchmark_summary,
        overall_calculation_trace=trace,
    )
