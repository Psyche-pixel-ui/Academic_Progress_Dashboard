"""
Initialize the Academic Progress Database with sample data
Run this script to create and populate the database
"""

from features.students.repository import AcademicRepository
from datetime import datetime, timedelta
import random
import hashlib

def init_database():
    """Initialize database with sample data"""
    # Create repository instance
    repo = AcademicRepository()
    # Create tables
    print("\n[DATABASE] Creating database tables...")
    repo.db.create_tables()
    
    # Add sample student
    print("\n[STUDENT] Adding student...")
    # Hash the new password
    default_password = "123"
    hashed_password = hashlib.sha256(default_password.encode()).hexdigest()
    from features.students.models import Student
    repo.add_student(Student(
        student_id="2024-00123",
        first_name="Psyche",
        last_name="",
        course="BS Psychology",
        year_level=3,
        password=hashed_password,
        email="psyche@um.edu.ph"
    ))
    print(f"  [INFO] Username: Psyche | Password: {default_password}")
    
    # Add subjects
    print("\n[SUBJECTS] Adding subjects...")
    subjects_data = [
        ("CS301", "Data Structures and Algorithms", 3, "1st Semester", "2024-2025"),
        ("CS302", "Database Management Systems", 3, "1st Semester", "2024-2025"),
        ("CS303", "Web Development", 3, "1st Semester", "2024-2025"),
        ("CS304", "Software Engineering", 3, "1st Semester", "2024-2025"),
    ]
    
    subject_ids = []
    for subject_code, subject_name, units, semester, school_year in subjects_data:
        subject_id = repo.add_subject(subject_code, subject_name, units, semester, school_year)
        if subject_id:
            subject_ids.append(subject_id)
    
    # Enroll student in subjects and add grades
    print("\n[ENROLLMENT] Enrolling student and adding grades...")
    grades_data = [
        (1.75, 1.50),  # Data Structures - Midterm, Final
        (2.0, 1.75),   # Database Management
        (1.50, 1.25),  # Web Development
        (2.25, 2.00),  # Software Engineering
    ]
    
    # Skipping enrollments and attendance as the new model uses Projects and Performance Tasks
    
    # Add attendance records
    # Skipping attendance records as the new model uses Projects and Performance Tasks
    
    # Add academic categories: Projects, Assignments, Performance Tasks
    print("\n[ACADEMIC CATEGORIES] Adding Projects, Assignments, and Performance Tasks...")
    academic_categories = {
        "Projects": [
            ("Final Project", "Major capstone project", "2024-12-15", 200),
            ("Portfolio Website", "Personal portfolio", "2024-12-01", 100),
            ("Final Web Project", "Full-stack application", "2024-12-22", 300),
            ("Final Project Presentation", "Present software project", "2024-12-20", 200),
        ],
        "Assignments": [
            ("Algorithm Analysis Quiz", "Quiz on time complexity", "2024-09-15", 50),
            ("SQL Queries Lab", "Practice SQL queries", "2024-09-25", 50),
            ("Form Validation", "Client-side validation", "2024-10-01", 100),
            ("Unit Testing", "Write unit tests", "2024-11-18", 100),
        ],
        "Performance Tasks": [
            ("Linked List Implementation", "Implement a doubly linked list", "2024-09-22", 100),
            ("Database Implementation", "Create actual database", "2024-10-25", 150),
            ("React Components", "Build React application", "2024-11-15", 150),
            ("Team Collaboration Report", "Group work evaluation", "2024-12-15", 100),
        ]
    }
    for subject_id in subject_ids:
        for category, items in academic_categories.items():
            for title, description, due_date, points in items:
                    if category == "Projects":
                        from features.students.models import Project
                        project = Project(
                            project_id=None,  # DB will assign
                            subject_id=subject_id,
                            title=title,
                            description=description,
                            due_date=due_date,
                            points=points
                        )
                        project_id = repo.add_project(project)
                        # Optionally simulate submission if needed
                    elif category == "Performance Tasks":
                        from features.students.models import PerformanceTask
                        perf_task = PerformanceTask(
                            task_id=None,  # DB will assign
                            subject_id=subject_id,
                            title=title,
                            description=description,
                            due_date=due_date,
                            points=points
                        )
                        perf_task_id = repo.add_performance_task(perf_task)
                        # Optionally simulate submission if needed
                    else:
                        assignment_id = repo.add_assignment(
                            subject_id, f"[{category}] {title}", description, due_date, points
                        )
                        if random.random() < 0.93:
                            score = random.uniform(75, 100)
                            repo.submit_assignment(
                                assignment_id,
                                "2024-00123",
                                score,
                                'graded'
                            )
    print("  [OK] Added Projects, Assignments, and Performance Tasks for all subjects")
    
    # Display summary
    print("\n" + "="*60)
    print("[SUCCESS] DATABASE INITIALIZATION COMPLETE!")
    print("="*60)
    
    # Show statistics
    student_info = repo.get_student("2024-00123")
    print(f"\n[STUDENT] {student_info.first_name} {student_info.last_name}")
    print(f"[COURSE] {student_info.course} - Year {student_info.year_level}")
    gpa = repo.get_overall_gpa("2024-00123")
    print(f"\n[GPA] Overall GPA: {gpa}")
    # Skipping attendance as the new model does not use it
    assignment_stats = repo.get_overall_assignment_stats("2024-00123")
    print(f"[ASSIGNMENTS] {assignment_stats['submitted_assignments']}/{assignment_stats['total_assignments']} completed")
    total_units = repo.get_total_units("2024-00123")
    print(f"[UNITS] Total Units Earned: {total_units}")
    
    print("\n" + "="*60)
    print("You can now run the application: python main.py")
    print("="*60 + "\n")
    
    repo.close()

if __name__ == "__main__":
    init_database()

