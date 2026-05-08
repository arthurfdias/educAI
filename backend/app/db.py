import os
import sqlite3
from contextlib import contextmanager

DB_PATH = os.environ.get(
    "PAINEL_DB_PATH",
    os.path.join(os.path.dirname(__file__), "..", "..", "projetos_ia.db"),
)

SCHEMA = """
CREATE TABLE IF NOT EXISTS projetos (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    "Título" TEXT,
    "Autores" TEXT,
    "Ano" TEXT,
    "Fonte" TEXT,
    "Link" TEXT,
    "Data" TEXT,
    "Tipo" TEXT
);
"""


@contextmanager
def get_conn():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    try:
        yield conn
    finally:
        conn.close()


def init_db() -> None:
    with get_conn() as conn:
        conn.executescript(SCHEMA)
        conn.commit()
