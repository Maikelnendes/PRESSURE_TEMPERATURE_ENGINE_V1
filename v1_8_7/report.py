"""Compact validation report builder."""

from .validation import validate_fluid_request, validate_property_result


def build_validation_report(request, result):
    request_valid = validate_fluid_request(request)
    property_report = validate_property_result(result)
    passed = request_valid and property_report["passed"]

    return {
        "module": "V1.8.7",
        "request_valid": request_valid,
        "property_validation": property_report,
        "status": "PASS" if passed else "FAIL",
    }
