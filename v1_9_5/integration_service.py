from datetime import datetime, timezone
from typing import Any
from v1_8_6.fluid_service import calculate_fluid_properties
from .integration_adapter import build_engine_request

def calculate_from_database(database, fluid_id: str, pressure_mpa: float,
                            temperature_k: float, **extra: Any) -> dict:
    """Calculate through V1.8.6 and retain V1.9.1 source metadata."""
    request = build_engine_request(database, fluid_id, pressure_mpa, temperature_k, **extra)
    record = database.get(fluid_id)
    result = calculate_fluid_properties(request)
    return {
        "fluid": {
            "fluid_id": record.fluid_id,
            "fluid_name": record.name,
            "database_fluid_type": record.fluid_type,
            "engine_fluid_type": request["fluid_type"],
            "data_source": record.data_source,
        },
        "request": {
            k: v for k, v in request.items()
            if k not in {"component", "fluid", "components"}
        },
        "result": result,
        "calculated_at": datetime.now(timezone.utc).isoformat(),
        "status": "CALCULATED",
    }
