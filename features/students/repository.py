import sqlite3
from models import Subject, Task

DB_PATH = "core/academic_progress.db"

class Repository:
    def __init__(self):
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()

    # Subject methods
    def get_subjects(self):
        self.cursor.execute("SELECT id, subject_name FROM subjects")
        return [Subject(id=row[0], name=row[1]) for row in self.cursor.fetchall()]

    def add_subject(self, name):
        self.cursor.execute("INSERT INTO subjects (subject_name) VALUES (?)", (name,))
        self.conn.commit()

    def delete_subject(self, subject_id):
        self.cursor.execute("DELETE FROM tasks WHERE subject_id=?", (subject_id,))
        self.cursor.execute("DELETE FROM subjects WHERE id=?", (subject_id,))
        self.conn.commit()

    # Task methods
    def get_tasks(self, subject_id):
        self.cursor.execute(
            "SELECT id, subject_id, category, title, due_date, remarks, done, progress FROM tasks WHERE subject_id=?",
            (subject_id,)
        )
        return [
            Task(*row)
            for row in self.cursor.fetchall()
        ]

    def add_task(self, task: Task):
        self.cursor.execute(
            """INSERT INTO tasks (subject_id, category, title, due_date, remarks, done, progress)
               VALUES (?, ?, ?, ?, ?, ?, ?)""",
            (task.subject_id, task.category, task.title, task.due_date, task.remarks, task.done, task.progress)
        )
        self.conn.commit()

    def update_task(self, task: Task):
        self.cursor.execute(
            """UPDATE tasks SET category=?, title=?, due_date=?, remarks=?, done=?, progress=?
               WHERE id=?""",
            (task.category, task.title, task.due_date, task.remarks, task.done, task.progress, task.id)
        )
        self.conn.commit()
