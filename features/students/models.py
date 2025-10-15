from dataclasses import dataclass

@dataclass
class Subject:
    id: int
    name: str

@dataclass
class Task:
    id: int
    subject_id: int
    category: str
    title: str
    due_date: str
    remarks: str
    done: bool
    progress: int
