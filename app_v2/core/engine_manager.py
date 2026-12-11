"""
PRESSURE TEMPERATURE ENGINE
V2.0.3 - Engine Manager

Mengelola eksekusi kalkulasi V1.7 dan Fluid Service V1.8.6.
"""

from app_v2.core.engine_registry import (
    get_calculation_definition,
    execute_legacy_calculation,
    get_fluid_engine,
)


class EngineManager:
    """Pusat pengelolaan eksekusi engineering engines."""

    def __init__(self, fluid_database=None):
        self.fluid_database = fluid_database

    # --------------------------------------------------------
    # LEGACY CALCULATION ENGINE
    # --------------------------------------------------------

    def get_calculation(self, calculation_key):
        """Mengambil definisi kalkulasi dari Registry V1.7."""
        return get_calculation_definition(calculation_key)

    def run_calculation(self, calculation_key, values):
        """Menjalankan kalkulasi melalui V1.7."""

        if not isinstance(values, dict):
            raise TypeError("Input kalkulasi harus berupa dictionary.")

        definition = self.get_calculation(calculation_key)

        result = execute_legacy_calculation(
            calculation_key,
            values,
        )

        return {
            "application_version": "2.0.3",
            "engine_type": "legacy_calculation",
            "calculation_key": calculation_key,
            "calculation_name": getattr(
                definition, "label", calculation_key
            ),
            "category": getattr(
                definition, "category", "Uncategorized"
            ),
            "status": "EXECUTED",
            "execution_result": result,
        }

    # --------------------------------------------------------
    # FLUID PROPERTY ENGINE
    # --------------------------------------------------------

    def get_fluid_engine_info(self, engine_key):
        """Mengambil informasi Fluid Engine."""
        return get_fluid_engine(engine_key)

    def run_fluid_request(self, request):
        """
        Menjalankan Fluid Service V1.8.6 menggunakan request langsung.
        """

        if not isinstance(request, dict):
            raise TypeError("Fluid request harus berupa dictionary.")

        engine_key = request.get("fluid_type")

        if not engine_key:
            raise ValueError("Parameter fluid_type wajib diisi.")

        engine_info = self.get_fluid_engine_info(engine_key)

        from v1_8_6.fluid_service import calculate_fluid_properties

        result = calculate_fluid_properties(request)

        return {
            "application_version": "2.0.3",
            "engine_type": "fluid_property",
            "engine_key": engine_key,
            "engine_name": engine_info["name"],
            "status": "CALCULATED",
            "result": result,
        }

    def run_fluid_from_database(
        self,
        fluid_id,
        pressure_mpa,
        temperature_k,
        **extra,
    ):
        """
        Menjalankan kalkulasi fluida menggunakan FluidDatabase
        melalui integration service V1.9.5.
        """

        if self.fluid_database is None:
            raise RuntimeError(
                "FluidDatabase belum diberikan ke EngineManager."
            )

        from v1_9_5.integration_service import calculate_from_database

        return calculate_from_database(
            database=self.fluid_database,
            fluid_id=fluid_id,
            pressure_mpa=pressure_mpa,
            temperature_k=temperature_k,
            **extra,
        )

    # --------------------------------------------------------
    # ENGINE STATUS
    # --------------------------------------------------------

    def get_engine_status(self):
        """Memeriksa ketersediaan engine V2."""

        from app_v2.core.engine_registry import get_registry_summary

        return get_registry_summary()
