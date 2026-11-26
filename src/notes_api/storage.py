"""SQLite storage for notes."""

import sqlite3


class NoteStore:
    def __init__(self, path: str) -> None:
        self.db = sqlite3.connect(path, check_same_thread=False)
        self.db.execute(
            "CREATE TABLE IF NOT EXISTS notes (id INTEGER PRIMARY KEY, title TEXT, body TEXT, tags TEXT)"
        )

    def add(self, title: str, body: str, tags: list[str]) -> int:
        cur = self.db.execute(
            "INSERT INTO notes (title, body, tags) VALUES (?, ?, ?)", (title, body, ",".join(tags))
        )
        self.db.commit()
        return cur.lastrowid

    def all(self) -> list[dict]:
        rows = self.db.execute("SELECT id, title, body, tags FROM notes ORDER BY id").fetchall()
        return [self._row(r) for r in rows]

    def search(self, text: str) -> list[dict]:
        like = f"%{text}%"
        rows = self.db.execute(
            "SELECT id, title, body, tags FROM notes WHERE title LIKE ? OR body LIKE ? OR tags LIKE ?",
            (like, like, like),
        ).fetchall()
        return [self._row(r) for r in rows]

    def delete(self, note_id: int) -> None:
        self.db.execute("DELETE FROM notes WHERE id = ?", (note_id,))
        self.db.commit()

    @staticmethod
    def _row(r) -> dict:
        return {"id": r[0], "title": r[1], "body": r[2], "tags": [t for t in r[3].split(",") if t]}
