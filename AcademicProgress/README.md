# Academic Progress Dashboard

A modern, beautiful desktop application for tracking academic progress at the University of Mindanao with **dynamic SQLite3 database integration**.

## Features

- **🔐 Student Login System**: Secure authentication with hashed passwords
- **Dashboard Overview**: View key metrics at a glance (GPA, Attendance, Assignments, Units Earned)
- **Subject Cards**: Detailed view of each subject with grades, midterm scores, attendance, and assignments
- **Modern UI**: Clean, professional interface with gradient backgrounds and card-based design
- **Interactive Elements**: Hover effects and clickable buttons for enhanced user experience
- **Dynamic Data**: All data is stored and retrieved from SQLite3 database
- **Real-time Updates**: Refresh button to reload data from database
- **Responsive Design**: Automatically adapts to database changes
- **Secure Authentication**: SHA-256 password hashing for security

## Requirements

- Python 3.8 or higher
- PyQt6
- SQLite3 (included with Python)

## Installation

1. Install the required dependencies:
```bash
pip install -r requirements.txt
```

2. Initialize the database with sample data:
```bash
python init_db.py
```

This will create `academic_progress.db` with:
- Sample student information
- 4 subjects with grades
- Attendance records (50 days per subject)
- Assignments and submissions
- Calculated statistics

## Usage

Run the application:
```bash
python main.py
```

### Login Credentials

**Demo Account:**
- **Student ID:** `2024-00123`
- **Password:** `student123`

The application will show a login window first. Enter the credentials above to access the dashboard.

## Features Overview

### Metrics Cards
- **Overall GPA**: Displays current GPA out of 4.0
- **Attendance**: Shows attendance percentage
- **Assignments**: Tracks completed assignments
- **Units Earned**: Displays total units earned

### Subject Cards
Each subject card shows:
- Subject name
- Current grade
- Midterm score
- Attendance percentage
- Assignment completion rate

### Action Buttons
- **Download Report**: Download academic progress report
- **View Analytics**: View detailed analytics
- **Export PDF**: Export dashboard to PDF format

## Student Information

The dashboard displays:
- Student name
- Student ID
- Course and year level

## Database Structure

The application uses SQLite3 with the following tables:

### Tables
- **students**: Student information (ID, name, course, year level, hashed password)
- **subjects**: Course subjects (code, name, units, semester)
- **enrollments**: Student enrollments with grades (midterm, final, overall)
- **attendance**: Daily attendance records (date, status, remarks)
- **assignments**: Assignment details (title, description, due date, points)
- **assignment_submissions**: Student submissions (date, score, status)

### Key Features
- Automatic GPA calculation from grades
- Attendance percentage tracking
- Assignment completion statistics
- Dynamic unit counting

## Customization

You can customize the dashboard by:
- **Adding students**: Use `database.py` methods to add new students
- **Adding subjects**: Enroll students in new subjects
- **Updating grades**: Modify midterm and final grades
- **Recording attendance**: Add daily attendance records
- **Managing assignments**: Create and submit assignments

### Example: Adding a New Student
```python
from database import AcademicDatabase
import hashlib

db = AcademicDatabase()

# Hash the password
password = "newpassword123"
hashed_password = hashlib.sha256(password.encode()).hexdigest()

db.add_student(
    student_id="2024-00124",
    first_name="Maria",
    last_name="Santos",
    course="BS Information Technology",
    year_level=2,
    password=hashed_password,
    email="maria.santos@um.edu.ph"
)
```

## UI Design

The application features:
- Gradient background (blue theme)
- Card-based layout
- Responsive design
- Modern typography
- Smooth hover effects
- Professional color scheme

## License

This is an educational project for academic purposes.

