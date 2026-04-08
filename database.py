import sqlite3
from pathlib import Path

DB_PATH = Path("data/ferreteria.db")

def get_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    if not DB_PATH.exists():
        DB_PATH.parent.mkdir(exist_ok=True)
        conn = get_connection()
        with open("schema.sql", "r") as f:
            conn.executescript(f.read())
        conn.close()