"""
PRESSURE TEMPERATURE ENGINE
V2.0.4 - Application Service

Orkestrasi kalkulasi, validasi dasar, history, dan PDF report.
V1 tetap dipertahankan sebagai baseline.
"""

import json
from dataclasses import asdict, is_dataclass
from datetime import datetime
from pathlib import Path

from app_v2.core.engine_manager import EngineManager


class ApplicationService:
    def __init__(
        self,
        fluid_database=None,
        history=None,
        output_dir="reports_v2",
    ):
        self.engine_manager = EngineManager(
            fluid_database=fluid_database
        )

        self.fluid_database = fluid_database
        self.history = history
        self.output_dir = Path(output_dir)

    # --------------------------------------------------------
    # BASIC VALIDATION
    # --------------------------------------------------------

    @staticmethod
    def validate_input(data, name="input"):
        if not isinstance(data, dict):
            raise TypeError(f"{name} harus berupa dictionary.")

        if not data:
            raise ValueError(f"{name} tidak boleh kosong.")

        for key, value in data.items():
            if value is None:
                raise ValueError(
                    f"Parameter '{key}' tidak boleh None."
                )

        return {
            "status": "BASIC_VALIDATION_PASS",
            "checked_parameters": len(data),
        }

    # --------------------------------------------------------
    # DATA NORMALIZATION
    # --------------------------------------------------------

    @staticmethod
    def to_json_safe(value):
        if is_dataclass(value):
            return ApplicationService.to_json_safe(asdict(value))

        if isinstance(value, dict):
            return {
                str(key): ApplicationService.to_json_safe(item)
                for key, item in value.items()
            }

        if isinstance(value, (list, tuple)):
            return [
                ApplicationService.to_json_safe(item)
                for item in value
            ]

        if isinstance(value, (str, int, float, bool)) or value is None:
            return value

        if hasattr(value, "__dict__"):
            return ApplicationService.to_json_safe(
                vars(value)
            )

        return str(value)

    # --------------------------------------------------------
    # HISTORY SERVICE
    # --------------------------------------------------------

    def _get_history(self):
        if self.history is not None:
            return self.history

        from v1_9_2.calculation_history import CalculationHistory

        self.history = CalculationHistory(
            db_path="data/calculation_history_v2.sqlite3"
        )

        return self.history

    def _record_history(
        self,
        category,
        title,
        inputs,
        results,
        trace=None,
    ):
        history = self._get_history()

        return history.add(
            category=category,
            engine_version="V2.0.4",
            title=title,
            inputs=self.to_json_safe(inputs),
            results=self.to_json_safe(results),
            trace=self.to_json_safe(trace),
            status="CALCULATED",
        )

    # --------------------------------------------------------
    # LEGACY CALCULATION WORKFLOW
    # --------------------------------------------------------

    def run_calculation(
        self,
        calculation_key,
        values,
        save_history=True,
    ):
        validation = self.validate_input(
            values,
            "calculation values",
        )

        execution = self.engine_manager.run_calculation(
            calculation_key,
            values,
        )

        raw_execution = execution["execution_result"]

        engine_result = getattr(
            raw_execution,
            "engine_result",
            raw_execution,
        )

        trace = getattr(
            raw_execution,
            "trace",
            None,
        )

        result_data = {
            "application_version": "2.0.4",
            "calculation_key": calculation_key,
            "calculation_name": execution["calculation_name"],
            "category": execution["category"],
            "validation": validation,
            "inputs": self.to_json_safe(values),
            "results": self.to_json_safe(engine_result),
            "trace": self.to_json_safe(trace),
            "status": "CALCULATED",
            "calculated_at": datetime.now().astimezone().isoformat(),
        }

        if save_history:
            result_data["history_id"] = self._record_history(
                category=execution["category"],
                title=execution["calculation_name"],
                inputs=values,
                results=result_data["results"],
                trace=result_data["trace"],
            )

        return result_data

    # --------------------------------------------------------
    # FLUID PROPERTY WORKFLOW
    # --------------------------------------------------------

    def run_fluid_calculation(
        self,
        fluid_id,
        pressure_mpa,
        temperature_k,
        save_history=True,
        **extra,
    ):
        if self.fluid_database is None:
            raise RuntimeError(
                "FluidDatabase belum dihubungkan."
            )

        inputs = {
            "fluid_id": fluid_id,
            "pressure_mpa": pressure_mpa,
            "temperature_k": temperature_k,
            **extra,
        }

        validation = self.validate_input(
            inputs,
            "fluid calculation inputs",
        )

        execution = self.engine_manager.run_fluid_from_database(
            fluid_id=fluid_id,
            pressure_mpa=pressure_mpa,
            temperature_k=temperature_k,
            **extra,
        )

        result_data = {
            "application_version": "2.0.4",
            "category": "Fluid Properties",
            "validation": validation,
            "inputs": self.to_json_safe(inputs),
            "results": self.to_json_safe(execution),
            "status": execution.get("status", "CALCULATED"),
            "calculated_at": datetime.now().astimezone().isoformat(),
        }

        if save_history:
            fluid_info = execution.get("fluid", {})
            title = fluid_info.get("fluid_name", fluid_id)

            result_data["history_id"] = self._record_history(
                category="Fluid Properties",
                title=f"Fluid Properties - {title}",
                inputs=inputs,
                results=result_data["results"],
            )

        return result_data

    # --------------------------------------------------------
    # PDF REPORT
    # --------------------------------------------------------

    def generate_report(
        self,
        calculation_data,
        title="Engineering Calculation Report",
        assumptions=None,
        references=None,
    ):
        if not isinstance(calculation_data, dict):
            raise TypeError(
                "Calculation data harus berupa dictionary."
            )

        self.output_dir.mkdir(
            parents=True,
            exist_ok=True,
        )

        from v1_9_3.engineering_report import (
            build_report_data,
            generate_pdf_report,
        )

        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")

        report_path = (
            self.output_dir
            / f"engineering_report_{timestamp}.pdf"
        )

        report_data = build_report_data(
            title=title,
            category=calculation_data.get(
                "category", "Engineering"
            ),
            engine_version="V2.0.4",
            inputs=calculation_data.get("inputs", {}),
            results=calculation_data.get("results", {}),
            trace=calculation_data.get("trace"),
            assumptions=assumptions or [],
            references=references or [],
            status="CALCULATED - NOT INDEPENDENTLY CERTIFIED",
        )

        generate_pdf_report(
            report_data,
            str(report_path),
        )

        return {
            "status": "REPORT_GENERATED",
            "report_path": str(report_path),
        }

    # --------------------------------------------------------
    # APPLICATION STATUS
    # --------------------------------------------------------

    def get_application_status(self):
        return {
            "application_version": "2.0.4",
            "engine_status": self.engine_manager.get_engine_status(),
            "history_connected": self.history is not None,
            "fluid_database_connected": self.fluid_database is not None,
            "output_directory": str(self.output_dir),
        }
