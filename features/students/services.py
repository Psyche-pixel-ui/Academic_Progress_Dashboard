# student_service.py
import sqlite3
import hashlib

DB_PATH = "core/academic_progress.db"

def hash_password(password: str) -> str:
    """Hashes a password using SHA-256."""
    return hashlib.sha256(password.encode()).hexdigest()


class StudentService:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        self.create_users_table()

    def create_users_table(self):
        """Create users table if it doesn't exist."""
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            student_id TEXT PRIMARY KEY,
            name TEXT,
            password_hash TEXT
        )
        """)
        self.conn.commit()

    def add_user(self, student_id: str, name: str, password: str):
        """Add a new user with hashed password."""
        password_hash = hash_password(password)
        self.cursor.execute("""
            INSERT OR REPLACE INTO users (student_id, name, password_hash)
            VALUES (?, ?, ?)
        """, (student_id, name, password_hash))
        self.conn.commit()

    def get_user(self, student_id: str):
        """Fetch user info by student_id."""
        self.cursor.execute("SELECT student_id, name, password_hash FROM users WHERE student_id=?", (student_id,))
        row = self.cursor.fetchone()
        if row:
            return {"student_id": row[0], "name": row[1], "password_hash": row[2]}
        return None

    def close(self):
        self.conn.close()
