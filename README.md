**Academic Progress Dashboard**

**Proponent(s)**

Mary Ann G. Nicolas – BSCS

**Project Overview**

The Academic Progress Dashboard is a student-focused system designed to help users
monitor and track their academic performance across various subjects. It provides an
organized overview of grades, assignments, projects, exams, and performance scores,
allowing students to visualize their academic progress. This system was developed using
Python (PyQt6) and SQLite3 for database management. Its goal is to make academic
tracking more efficient and user-friendly.

**Features**

• ■ Personalized Dashboard View – Displays the student’s name, welcome message,
and motivational quote based on their progress.

• ■ Subject Tracking – Automatically loads all subjects from the database and shows
individual progress bars for each subject.

• ■ Dynamic Progress Calculation – Calculates average progress, total tasks, and
completed tasks in real time using data from the SQLite database.

• ■ Motivational System – Generates encouraging messages based on the student’s
performance (e.g., 'Great job!' or 'Keep pushing forward!').

• ■ Stat Cards Overview – Displays visually appealing statistic cards for Total Subjects,
Total Tasks, Completed Tasks, and Overall Progress Percentage.

• ■ Modern and Responsive UI – Uses PyQt6 with gradient headers, rounded cards,
and animated progress bars for a clean, modern look.

• ■ Database Integration – Connects to academic_progress.db using SQLite3 to
retrieve and compute subject progress data.

• ■■ Automatic Updates – When new subjects or tasks are added, the dashboard
automatically updates the statistics and progress bars.

• ■ Color-Coded Progress Indicators – Uses dynamic colors to indicate progress levels
(Green, Orange, Yellow, Red).

**Code Design and Structure**

• main.py – serves as the main entry point of the application

• core/ – contains the SQLite database (academic_progress.db)

• features/ – includes organized modules for Students, Subjects, and Dashboard tabs

• ui/ – manages user interface dialogs (Login, Register, etc.)

• assets/ – stores icons or additional UI elements

The project follows clean naming conventions and includes comments to make the code
readable and easy to maintain.

**Screenshots**

Include screenshots such as:

• Login and Register Screens

<p align="center">
  <img src="https://github.com/Psyche-pixel-ui/Academic_Progress_Dashboard/assets/LOGIN.png" width="400" alt="Login Screen">
  <img src="https://github.com/Psyche-pixel-ui/Academic_Progress_Dashboard/assets/REGISTER.png" width="400" alt="Register Screen">
</p>

• Dashboard View (Progress Overview)

<p align="center">
  <img src="https://github.com/Psyche-pixel-ui/Academic_Progress_Dashboard/assets/DASHBOARD.png" width="700" alt="Dashboard Overview">
</p>


• Student Data Table

<p align="center">
  <img src="https://github.com/Psyche-pixel-ui/Academic_Progress_Dashboard/assets/STUDENT.png" width="700" alt="Student View">
</p>

**How to Run the Program**
1. Make sure Python 3.x is installed.
2. Install required dependencies using:
pip install PyQt6 matplotlib
3. Open the project folder in an IDE or terminal.
4. Run the program with:
python main.py
5. The system will open with the login interface, where you can register and begin tracking
academic records