"""Structured, JSON-serializable calculation trace records. No eval/exec is used."""
from dataclasses import dataclass, asdict
from typing import Any, Mapping, Sequence
from .formula_catalog import get_formula

@dataclass(frozen=True)
class CalculationTrace:
    formula_id: str
    formula_name: str
    source_version: str
    equation: str
    inputs: dict
    substitution: str
    steps: tuple
    result_name: str
    result_value: Any
    result_unit: str
    assumptions: str
    status: str = "CALCULATED"

    def to_dict(self) -> dict:
        data = asdict(self)
        data["steps"] = list(self.steps)
        return data

    def to_text(self) -> str:
        lines = [self.formula_name, f"Formula: {self.equation}", "Inputs:"]
        lines.extend(f"  - {key}: {value}" for key, value in self.inputs.items())
        lines.extend([f"Substitution: {self.substitution}", "Calculation steps:"])
        lines.extend(f"  {i}. {step}" for i, step in enumerate(self.steps, 1))
        lines.extend([f"Result: {self.result_name} = {self.result_value} {self.result_unit}", f"Assumptions: {self.assumptions}", f"Status: {self.status}"])
        return "\n".join(lines)

def build_trace(formula_id: str, *, inputs: Mapping[str, Any], substitution: str,
                steps: Sequence[str], result_value: Any, status: str = "CALCULATED") -> CalculationTrace:
    """Build trace using values returned by the actual calculation caller.

    Caller must pass actual engine inputs/result; this function never recalculates
    or fabricates a result. Substitution/steps must be prepared by the adapter.
    """
    formula = get_formula(formula_id)
    if not isinstance(inputs, Mapping):
        raise TypeError("inputs must be a mapping")
    if not substitution or not isinstance(substitution, str):
        raise ValueError("substitution must be a non-empty string")
    if not steps or any(not isinstance(step, str) or not step for step in steps):
        raise ValueError("steps must contain non-empty strings")
    if status not in {"CALCULATED", "PASS", "WARNING", "FAIL", "NOT_RUN"}:
        raise ValueError("Unsupported trace status")
    return CalculationTrace(formula_id, formula.name, formula.source_version,
        formula.display_equation, dict(inputs), substitution, tuple(steps),
        formula.result_name, result_value, formula.result_unit, formula.assumptions, status)
