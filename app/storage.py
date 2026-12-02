import os

import psycopg


class MemoryStorage:
    def __init__(self):
        self.notes = {}
        self.next_id = 1

    def create(self, text):
        note_id = self.next_id
        self.next_id += 1
        self.notes[note_id] = text
        return note_id

    def get(self, note_id):
        return self.notes.get(note_id)

    def delete(self, note_id):
        return self.notes.pop(note_id, None) is not None


class PostgresStorage:
    def __init__(self, url):
        self.url = url
        with psycopg.connect(self.url) as conn:
            conn.execute(
                "CREATE TABLE IF NOT EXISTS notes "
                "(id serial PRIMARY KEY, text text NOT NULL)"
            )

    def create(self, text):
        with psycopg.connect(self.url) as conn:
            row = conn.execute(
                "INSERT INTO notes (text) VALUES (%s) RETURNING id", (text,)
            ).fetchone()
            return row[0]

    def get(self, note_id):
        with psycopg.connect(self.url) as conn:
            row = conn.execute(
                "SELECT text FROM notes WHERE id = %s", (note_id,)
            ).fetchone()
            return row[0] if row else None

    def delete(self, note_id):
        with psycopg.connect(self.url) as conn:
            cur = conn.execute("DELETE FROM notes WHERE id = %s", (note_id,))
            return cur.rowcount > 0


def get_storage():
    url = os.getenv("DATABASE_URL")
    if url:
        return PostgresStorage(url)
    return MemoryStorage()