"""SQLite-backed fluid database. SI units and source metadata are explicit."""
from __future__ import annotations
from contextlib import contextmanager
from dataclasses import dataclass, asdict
from pathlib import Path
from typing import Optional
import sqlite3

@dataclass
class FluidRecord:
    fluid_id: str
    name: str
    fluid_type: str
    molar_mass_kg_mol: Optional[float] = None
    critical_temperature_k: Optional[float] = None
    critical_pressure_mpa: Optional[float] = None
    acentric_factor: Optional[float] = None
    data_source: str = ""
    notes: str = ""

    def validate(self):
        if not self.fluid_id.strip() or not self.name.strip():
            raise ValueError("fluid_id and name are required")
        if self.fluid_type not in {"water_steam", "pure_gas", "custom_gas", "gas_mixture"}:
            raise ValueError("unsupported fluid_type")
        for key in ("molar_mass_kg_mol", "critical_temperature_k", "critical_pressure_mpa"):
            value = getattr(self, key)
            if value is not None and value <= 0:
                raise ValueError(f"{key} must be positive")
        if self.acentric_factor is not None and not (-1.0 < self.acentric_factor < 2.0):
            raise ValueError("acentric_factor is outside the supported validation range")
        if not self.data_source.strip():
            raise ValueError("data_source is required")
        return self

class FluidDatabase:
    def __init__(self, db_path="data/fluid_database_v1_9.sqlite3"):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        self._initialize()

    @contextmanager
    def _connect(self):
        """Yield a SQLite connection and ALWAYS close it after use.

        sqlite3.Connection's context manager commits/rolls back transactions,
        but does not close the connection. Explicit close prevents locked DB
        files on Windows, especially in temporary-directory unit tests.
        """
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        try:
            with con:
                yield con
        finally:
            con.close()

    def _initialize(self):
        with self._connect() as con:
            con.execute("""CREATE TABLE IF NOT EXISTS fluids (
                fluid_id TEXT PRIMARY KEY, name TEXT NOT NULL, fluid_type TEXT NOT NULL,
                molar_mass_kg_mol REAL, critical_temperature_k REAL,
                critical_pressure_mpa REAL, acentric_factor REAL,
                data_source TEXT NOT NULL, notes TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP,
                updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
            )""")
            con.execute("CREATE INDEX IF NOT EXISTS idx_fluids_name ON fluids(name)")

    def add(self, record: FluidRecord):
        record.validate()
        data = asdict(record)
        with self._connect() as con:
            con.execute("""INSERT INTO fluids
                (fluid_id,name,fluid_type,molar_mass_kg_mol,critical_temperature_k,
                 critical_pressure_mpa,acentric_factor,data_source,notes)
                 VALUES (:fluid_id,:name,:fluid_type,:molar_mass_kg_mol,:critical_temperature_k,
                 :critical_pressure_mpa,:acentric_factor,:data_source,:notes)""", data)
        return self.get(record.fluid_id)

    def update(self, fluid_id: str, **changes):
        current = self.get(fluid_id)
        if current is None:
            raise KeyError(fluid_id)
        allowed = set(FluidRecord.__dataclass_fields__) - {"fluid_id"}
        unknown = set(changes) - allowed
        if unknown:
            raise ValueError(f"unsupported fields: {sorted(unknown)}")
        payload = asdict(current)
        payload.update(changes)
        updated = FluidRecord(**payload).validate()
        data = asdict(updated)
        with self._connect() as con:
            con.execute("""UPDATE fluids SET name=:name, fluid_type=:fluid_type,
                molar_mass_kg_mol=:molar_mass_kg_mol,
                critical_temperature_k=:critical_temperature_k,
                critical_pressure_mpa=:critical_pressure_mpa,
                acentric_factor=:acentric_factor,data_source=:data_source,
                notes=:notes,updated_at=CURRENT_TIMESTAMP WHERE fluid_id=:fluid_id""", data)
        return self.get(fluid_id)

    def get(self, fluid_id: str):
        with self._connect() as con:
            row = con.execute("SELECT * FROM fluids WHERE fluid_id=?", (fluid_id,)).fetchone()
        return self._to_record(row) if row else None

    def search(self, query=""):
        with self._connect() as con:
            rows = con.execute("""SELECT * FROM fluids
                WHERE name LIKE ? OR fluid_id LIKE ? ORDER BY name""",
                (f"%{query}%", f"%{query}%")).fetchall()
        return [self._to_record(row) for row in rows]

    def delete(self, fluid_id: str):
        with self._connect() as con:
            cur = con.execute("DELETE FROM fluids WHERE fluid_id=?", (fluid_id,))
            return cur.rowcount == 1

    def to_property_request(self, fluid_id: str, pressure_mpa: float, temperature_k: float,
                            **extra):
        """Build a V1.8.6-style request payload; caller still chooses/validates model."""
        record = self.get(fluid_id)
        if record is None:
            raise KeyError(fluid_id)
        request = {"fluid_type": record.fluid_type, "pressure_mpa": pressure_mpa,
                   "temperature_k": temperature_k, "fluid_id": record.fluid_id,
                   "fluid_name": record.name, "data_source": record.data_source}
        if record.fluid_type in {"pure_gas", "custom_gas"}:
            request["component"] = {
                "name": record.name,
                "critical_temperature_k": record.critical_temperature_k,
                "critical_pressure_mpa": record.critical_pressure_mpa,
                "acentric_factor": record.acentric_factor,
                "molar_mass_kg_mol": record.molar_mass_kg_mol,
            }
        request.update(extra)
        return request

    @staticmethod
    def _to_record(row):
        if row is None:
            return None
        keys = FluidRecord.__dataclass_fields__.keys()
        return FluidRecord(**{key: row[key] for key in keys})
