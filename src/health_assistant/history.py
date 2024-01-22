"""SQLite screening log repository."""

from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
import sqlite3
from typing import Dict, List


class ScreeningHistoryStore:
    def __init__(self, db_path: str):
        self.db_path = db_path
        if db_path != ":memory:":
            Path(db_path).parent.mkdir(parents=True, exist_ok=True)
        self._init_schema()

    @contextmanager
    def _connect(self):
        conn = sqlite3.connect(self.db_path)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        finally:
            conn.close()

    def _init_schema(self) -> None:
        with self._connect() as conn:
            conn.execute(
                """
                CREATE TABLE IF NOT EXISTS screenings (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    condition TEXT NOT NULL,
                    prediction INTEGER NOT NULL,
                    probability REAL NOT NULL,
                    risk_tier TEXT NOT NULL,
                    backend TEXT NOT NULL,
                    created_at TEXT NOT NULL
                )
                """
            )


    def record(self, condition: str, prediction: int, probability: float, risk_tier: str, backend: str) -> None:
        ts = datetime.now(timezone.utc).isoformat()
        with self._connect() as conn:
            conn.execute(
                "INSERT INTO screenings (condition, prediction, probability, risk_tier, backend, created_at) VALUES (?, ?, ?, ?, ?, ?)",
                (condition, prediction, probability, risk_tier, backend, ts),
            )

    def recent(self, limit: int = 20) -> List[Dict]:
        safe_limit = max(1, min(200, int(limit)))
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT id, condition, prediction, probability, risk_tier, backend, created_at FROM screenings ORDER BY id DESC LIMIT ?",
                (safe_limit,),
            ).fetchall()
        return [dict(r) for r in rows]

    def summary_counts(self) -> Dict[str, int]:
        with self._connect() as conn:
            rows = conn.execute(
                "SELECT condition, COUNT(*) AS cnt FROM screenings GROUP BY condition"
            ).fetchall()
        return {r["condition"]: int(r["cnt"]) for r in rows}
