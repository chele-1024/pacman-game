
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).parent / "pacman.db"


def get_connection():
    return sqlite3.connect(DB_PATH)


def create_table():
    with get_connection() as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS high_score (
                id INTEGER PRIMARY KEY CHECK (id = 1),
                score INTEGER NOT NULL DEFAULT 0
            )
        """)

        conn.execute("""
            INSERT OR IGNORE INTO high_score (id, score)
            VALUES (1, 0)
        """)


def get_high_score():
    with get_connection() as conn:
        result = conn.execute(
            "SELECT score FROM high_score WHERE id = 1"
        ).fetchone()

    return result[0] if result else 0


def save_high_score(score):
    with get_connection() as conn:
        conn.execute("""
            UPDATE high_score
            SET score = ?
            WHERE id = 1 AND score < ?
        """, (score, score))
