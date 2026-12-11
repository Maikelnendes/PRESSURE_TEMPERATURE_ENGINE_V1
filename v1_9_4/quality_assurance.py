"""Extensible QA runner; external engine benchmarks are registered as callable checks."""
from dataclasses import dataclass, asdict
from datetime import datetime, timezone
import json
from pathlib import Path
from typing import Callable

@dataclass
class QACheck:
    name: str
    function: Callable[[], object]
    category: str = "general"

@dataclass
class QAResult:
    name: str
    category: str
    passed: bool
    detail: str
    duration_seconds: float

def run_qa_suite(checks):
    import time
    results = []
    for check in checks:
        start = time.perf_counter()
        try:
            outcome = check.function()
            passed = outcome is not False
            detail = str(outcome) if outcome is not None else "Completed"
        except Exception as exc:
            passed, detail = False, f"{type(exc).__name__}: {exc}"
        results.append(QAResult(check.name, check.category, passed, detail,
                                time.perf_counter() - start))
    total = len(results)
    passed = sum(item.passed for item in results)
    return {"generated_at": datetime.now(timezone.utc).isoformat(),
            "summary": {"total": total, "passed": passed, "failed": total-passed,
                        "status": "PASS" if total == passed else "FAIL"},
            "results": [asdict(item) for item in results]}

def write_qa_json(report, output_path):
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8")
    return str(path)
