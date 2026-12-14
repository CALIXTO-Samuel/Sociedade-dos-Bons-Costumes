"""Persistência SQLite local do protótipo.

O armazenamento é destinado ao desenvolvimento local. Antes de qualquer
implantação pública, adicionar autenticação, autorização por proprietário,
migrações e PostgreSQL gerenciado.
"""

import json
import os
import sqlite3
from pathlib import Path
from threading import RLock

from app.domain.character_engine import CharacterState


class CharacterRepository:
    def __init__(self, database_path: str | None = None) -> None:
        default_path = Path(__file__).resolve().parents[1] / "data" / "ashbourne.sqlite3"
        self.database_path = database_path or os.getenv("ASHBOURNE_DB_PATH", str(default_path))
        if self.database_path != ":memory:":
            Path(self.database_path).parent.mkdir(parents=True, exist_ok=True)
        self._connection = sqlite3.connect(self.database_path, check_same_thread=False)
        self._connection.row_factory = sqlite3.Row
        self._lock = RLock()
        with self._connection:
            self._connection.execute(
                "CREATE TABLE IF NOT EXISTS characters (id TEXT PRIMARY KEY, state_json TEXT NOT NULL)"
            )

    def save(self, character: CharacterState) -> None:
        payload = json.dumps(character.to_dict(), ensure_ascii=False)
        with self._lock, self._connection:
            self._connection.execute(
                "INSERT INTO characters (id, state_json) VALUES (?, ?) "
                "ON CONFLICT(id) DO UPDATE SET state_json = excluded.state_json",
                (character.id, payload),
            )

    def get(self, character_id: str) -> dict | None:
        with self._lock:
            row = self._connection.execute(
                "SELECT state_json FROM characters WHERE id = ?", (character_id,)
            ).fetchone()
        return json.loads(row["state_json"]) if row else None

    def close(self) -> None:
        with self._lock:
            self._connection.close()
