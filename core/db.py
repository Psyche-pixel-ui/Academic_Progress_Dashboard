# core/db.py
import sqlite3
import os

DB_PATH = "core/academic_progress.db"

# Ensure core folder exists
os.makedirs("core", exist_ok=True)

def get_connection():
    """Return a connection to the database."""
    return sqlite3.connect(DB_PATH)

def init_db():
    conn = get_connection()
    cursor = conn.cursor()

    # -----------------------------
    # Students table
    # -----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT UNIQUE NOT NULL,
        name TEXT NOT NULL,
        course TEXT NOT NULL,
        year_level TEXT,
        password TEXT,
        email TEXT,
        phone TEXT
    )
    """)

    # -----------------------------
    # Subjects table
    # -----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS subjects (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject_name TEXT NOT NULL
    )
    """)

    # -----------------------------
    # Tasks table
    # -----------------------------
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS tasks (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        subject_id INTEGER NOT NULL,
        category TEXT NOT NULL,
        title TEXT NOT NULL,
        remarks TEXT,
        done INTEGER DEFAULT 0,
        progress INTEGER DEFAULT 0,
        FOREIGN KEY (subject_id) REFERENCES subjects(id)
    )
    """)

    conn.commit()
    conn.close()
    print(f"✅ Database initialized at {DB_PATH}")

# Auto-initialize when imported
init_db()
