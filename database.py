import sqlite3
from pathlib import Path
from datetime import datetime

DB_PATH = Path(__file__).parent / "projects.db"


def init_db():
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            CREATE TABLE IF NOT EXISTS projects (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                tema TEXT NOT NULL,
                duracion TEXT NOT NULL,
                estilo TEXT NOT NULL,
                publico TEXT,
                fecha TEXT NOT NULL,
                estado TEXT DEFAULT 'Pendiente'
            )
        """)


def save_project(tema, duracion, estilo, publico):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            INSERT INTO projects
            (tema, duracion, estilo, publico, fecha)
            VALUES (?, ?, ?, ?, ?)
        """, (
            tema,
            duracion,
            estilo,
            publico,
            datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        ))


def get_projects():
    with sqlite3.connect(DB_PATH) as conn:
        conn.row_factory = sqlite3.Row
        return conn.execute("""
            SELECT * FROM projects
            ORDER BY id DESC
        """).fetchall()


def delete_project(project_id):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            DELETE FROM projects WHERE id = ?
        """, (project_id,))


def update_database():
    with sqlite3.connect(DB_PATH) as conn:
        columns = conn.execute(
            "PRAGMA table_info(projects)"
        ).fetchall()

        column_names = [column[1] for column in columns]

        if "guion" not in column_names:
            conn.execute(
                "ALTER TABLE projects ADD COLUMN guion TEXT DEFAULT ''"
            )


def save_script(project_id, script):
    with sqlite3.connect(DB_PATH) as conn:
        conn.execute("""
            UPDATE projects
            SET guion = ?, estado = ?
            WHERE id = ?
        """, (script, "Guion generado", project_id))


def get_script(project_id):
    with sqlite3.connect(DB_PATH) as conn:
        result = conn.execute(
            "SELECT guion FROM projects WHERE id = ?",
            (project_id,)
        ).fetchone()

        return result[0] if result else ""