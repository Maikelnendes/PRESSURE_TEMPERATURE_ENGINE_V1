"""SQLite calculation history with JSON-safe input/output/trace payloads."""
from pathlib import Path
from contextlib import contextmanager
import json, sqlite3
from datetime import datetime, timezone

def _json_default(value):
    if hasattr(value, "__dict__"):
        return value.__dict__
    if hasattr(value, "isoformat"):
        return value.isoformat()
    raise TypeError(f"Object of type {type(value).__name__} is not JSON serializable")

class CalculationHistory:
    def __init__(self, db_path="data/calculation_history_v1_9.sqlite3"):
        self.db_path = str(db_path)
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        with self._connect() as con:
            con.execute("""CREATE TABLE IF NOT EXISTS calculation_history (
                calculation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                created_at TEXT NOT NULL, category TEXT NOT NULL,
                engine_version TEXT NOT NULL, title TEXT NOT NULL,
                inputs_json TEXT NOT NULL, results_json TEXT NOT NULL,
                trace_json TEXT NOT NULL DEFAULT '[]', status TEXT NOT NULL DEFAULT 'RECORDED'
            )""")
            con.execute("CREATE INDEX IF NOT EXISTS idx_history_created ON calculation_history(created_at)")

    @contextmanager
    def _connect(self):
        """Open a SQLite connection and always close it after use.

        sqlite3.Connection as a context manager commits/rolls back transactions,
        but does not close the connection. Explicitly closing here prevents
        database-file locks, especially on Windows temporary directories.
        """
        con = sqlite3.connect(self.db_path)
        con.row_factory = sqlite3.Row
        try:
            with con:
                yield con
        finally:
            con.close()

    def add(self, category, engine_version, title, inputs, results, trace=None, status="RECORDED"):
        if not all(str(x).strip() for x in (category, engine_version, title, status)):
            raise ValueError("category, engine_version, title and status are required")
        created = datetime.now(timezone.utc).isoformat()
        payload = (created, str(category), str(engine_version), str(title),
                   json.dumps(inputs, default=_json_default, ensure_ascii=False),
                   json.dumps(results, default=_json_default, ensure_ascii=False),
                   json.dumps(trace or [], default=_json_default, ensure_ascii=False), str(status))
        with self._connect() as con:
            cur = con.execute("""INSERT INTO calculation_history
                (created_at,category,engine_version,title,inputs_json,results_json,trace_json,status)
                VALUES (?,?,?,?,?,?,?,?)""", payload)
            calc_id = cur.lastrowid
        return self.get(calc_id)

    def get(self, calculation_id):
        with self._connect() as con:
            row = con.execute("SELECT * FROM calculation_history WHERE calculation_id=?",
                              (calculation_id,)).fetchone()
        return self._decode(row) if row else None

    def list(self, limit=100, category=None):
        if limit < 1:
            raise ValueError("limit must be >= 1")
        with self._connect() as con:
            if category:
                rows = con.execute("""SELECT * FROM calculation_history WHERE category=?
                    ORDER BY calculation_id DESC LIMIT ?""", (category, limit)).fetchall()
            else:
                rows = con.execute("""SELECT * FROM calculation_history
                    ORDER BY calculation_id DESC LIMIT ?""", (limit,)).fetchall()
        return [self._decode(row) for row in rows]

    def search(self, text, limit=100):
        term = f"%{text}%"
        with self._connect() as con:
            rows = con.execute("""SELECT * FROM calculation_history
                WHERE title LIKE ? OR category LIKE ? ORDER BY calculation_id DESC LIMIT ?""",
                (term, term, limit)).fetchall()
        return [self._decode(row) for row in rows]

    def delete(self, calculation_id):
        with self._connect() as con:
            cur = con.execute("DELETE FROM calculation_history WHERE calculation_id=?", (calculation_id,))
            return cur.rowcount == 1

    @staticmethod
    def _decode(row):
        if row is None: return None
        item = dict(row)
        for key in ("inputs_json", "results_json", "trace_json"):
            item[key.replace("_json", "")] = json.loads(item.pop(key))
        return item
