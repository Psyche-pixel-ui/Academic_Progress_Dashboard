import sqlite3
from PyQt6.QtWidgets import (QWidget, QVBoxLayout, QHBoxLayout, QLabel,
                             QFrame, QScrollArea, QGridLayout, QProgressBar)
from matplotlib.backends.backend_qt5agg import FigureCanvasQTAgg as FigureCanvas
import matplotlib.pyplot as plt
from PyQt6.QtCore import Qt, QPropertyAnimation, QEasingCurve
from PyQt6.QtGui import QFont
from matplotlib.patches import Patch
import random

DB_PATH = "core/academic_progress.db"


class DashboardTab(QWidget):
    def __init__(self):
        super().__init__()

        # Main layout with scroll area
        main_layout = QVBoxLayout()
        main_layout.setSpacing(0)
        main_layout.setContentsMargins(0, 0, 0, 0)

        # Scroll area for dashboard content
        scroll = QScrollArea()
        scroll.setWidgetResizable(True)
        scroll.setStyleSheet("""
            QScrollArea {
                border: none;
                background-color: #f0f4f8;
            }
        """)

        # Container widget
        container = QWidget()
        self.layout = QVBoxLayout(container)
        self.layout.setSpacing(20)
        self.layout.setContentsMargins(20, 20, 20, 20)

        # Header Section
        header_frame = QFrame()
        header_frame.setStyleSheet("""
            QFrame {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1,
                    stop:0 #667eea, stop:1 #764ba2);
                border-radius: 15px;
                padding: 20px;
            }
        """)
        header_layout = QVBoxLayout(header_frame)

        self.title = QLabel("📊 Academic Progress Dashboard")
        self.title.setFont(QFont("Arial", 24, QFont.Weight.Bold))
        self.title.setStyleSheet("color: white; padding: 5px;")
        self.title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(self.title)

        self.student_label = QLabel("")
        self.student_label.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        self.student_label.setStyleSheet("color: white; padding: 5px;")
        self.student_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(self.student_label)

        self.motivation_label = QLabel("")
        self.motivation_label.setFont(QFont("Arial", 12))
        self.motivation_label.setStyleSheet("color: #e0e7ff; padding: 5px;")
        self.motivation_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        header_layout.addWidget(self.motivation_label)

        self.layout.addWidget(header_frame)

        # Stats Cards Container
        self.stats_container = QFrame()
        self.stats_layout = QGridLayout(self.stats_container)
        self.stats_layout.setSpacing(15)
        self.layout.addWidget(self.stats_container)

        # Subject Progress Container
        self.subjects_frame = QFrame()
        self.subjects_frame.setStyleSheet("""
            QFrame {
                background-color: white;
                border-radius: 15px;
                padding: 20px;
            }
        """)
        self.subjects_layout = QVBoxLayout(self.subjects_frame)

        subjects_title = QLabel("📚 Subject Progress Breakdown")
        subjects_title.setFont(QFont("Arial", 16, QFont.Weight.Bold))
        subjects_title.setStyleSheet("color: #2d3748; padding-bottom: 10px;")
        self.subjects_layout.addWidget(subjects_title)

        self.layout.addWidget(self.subjects_frame)

        scroll.setWidget(container)
        main_layout.addWidget(scroll)
        self.setLayout(main_layout)

    def set_student_name(self, name: str):
        self.student_label.setText(f"🎓 Welcome back, {name}!")
        self.update_dashboard({})

    def create_stat_card(self, icon, title, value, color):
        """Create a beautiful stat card"""
        card = QFrame()
        card.setStyleSheet(f"""
            QFrame {{
                background-color: white;
                border-radius: 12px;
                border-left: 5px solid {color};
                padding: 15px;
            }}
            QFrame:hover {{
                background-color: #f7fafc;
            }}
        """)

        layout = QVBoxLayout(card)
        layout.setSpacing(5)

        # Icon and value in same row
        top_layout = QHBoxLayout()
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Arial", 28))
        icon_label.setStyleSheet(f"color: {color};")

        value_label = QLabel(str(value))
        value_label.setFont(QFont("Arial", 32, QFont.Weight.Bold))
        value_label.setStyleSheet(f"color: {color};")
        value_label.setAlignment(Qt.AlignmentFlag.AlignRight)

        top_layout.addWidget(icon_label)
        top_layout.addStretch()
        top_layout.addWidget(value_label)

        title_label = QLabel(title)
        title_label.setFont(QFont("Arial", 11))
        title_label.setStyleSheet("color: #718096;")

        layout.addLayout(top_layout)
        layout.addWidget(title_label)

        return card

    def create_subject_progress_bar(self, subject_name, progress, color):
        """Create animated progress bar for each subject"""
        container = QFrame()
        container.setStyleSheet("""
            QFrame {
                background-color: #f7fafc;
                border-radius: 8px;
                padding: 12px;
                margin: 5px 0px;
            }
        """)

        layout = QVBoxLayout(container)
        layout.setSpacing(8)

        # Subject name and percentage
        header_layout = QHBoxLayout()
        name_label = QLabel(subject_name)
        name_label.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        name_label.setStyleSheet("color: #2d3748;")

        percent_label = QLabel(f"{int(progress)}%")
        percent_label.setFont(QFont("Arial", 13, QFont.Weight.Bold))
        percent_label.setStyleSheet(f"color: {color};")

        header_layout.addWidget(name_label)
        header_layout.addStretch()
        header_layout.addWidget(percent_label)

        # Progress bar
        progress_bar = QProgressBar()
        progress_bar.setMaximum(100)
        progress_bar.setValue(int(progress))
        progress_bar.setTextVisible(False)
        progress_bar.setFixedHeight(12)
        progress_bar.setStyleSheet(f"""
            QProgressBar {{
                border: none;
                border-radius: 6px;
                background-color: #e2e8f0;
            }}
            QProgressBar::chunk {{
                border-radius: 6px;
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 {color}, stop:1 {self.lighten_color(color)});
            }}
        """)

        layout.addLayout(header_layout)
        layout.addWidget(progress_bar)

        return container

    def lighten_color(self, color):
        """Lighten a hex color"""
        colors = {
            "#4caf50": "#81c784",
            "#ff9800": "#ffb74d",
            "#ffeb3b": "#fff176",
            "#f44336": "#e57373",
            "#2196f3": "#64b5f6"
        }
        return colors.get(color, color)

    def get_motivational_message(self, avg_progress):
        """Get motivational message based on progress"""
        if avg_progress >= 90:
            messages = ["Outstanding work! 🌟", "You're crushing it! 🚀", "Incredible progress! 💪"]
        elif avg_progress >= 75:
            messages = ["Great job! Keep it up! 🎯", "You're doing amazing! ⭐", "Excellent progress! 🔥"]
        elif avg_progress >= 50:
            messages = ["Good work! Stay consistent! 💪", "You're on the right track! 🌱", "Keep pushing forward! 🎯"]
        elif avg_progress >= 25:
            messages = ["You can do this! 💪", "Every step counts! 🌟", "Keep moving forward! 🚀"]
        else:
            messages = ["Let's get started! 🌱", "You've got this! 💪", "Time to shine! ⭐"]
        return random.choice(messages)

    def get_progress_color(self, progress):
        """Get color based on progress value"""
        if progress >= 75:
            return "#4caf50"  # Green
        elif progress >= 50:
            return "#ff9800"  # Orange
        elif progress >= 25:
            return "#ffeb3b"  # Yellow
        else:
            return "#f44336"  # Red

    def update_dashboard(self, _):
        # Clear previous stats cards
        while self.stats_layout.count():
            item = self.stats_layout.takeAt(0)
            if item.widget():
                item.widget().deleteLater()

        # Clear previous subject progress bars
        while self.subjects_layout.count() > 1:  # Keep the title
            item = self.subjects_layout.takeAt(1)
            if item.widget():
                item.widget().deleteLater()

        # Connect to DB
        conn = sqlite3.connect(DB_PATH)
        cursor = conn.cursor()

        # Get all subjects and their progress
        cursor.execute("SELECT id, subject_name FROM subjects")
        subjects = cursor.fetchall()

        subject_names = []
        progress_values = []
        total_tasks = 0
        completed_tasks = 0

        for subject_id, subject_name in subjects:
            cursor.execute("SELECT COUNT(*), SUM(done), AVG(progress) FROM tasks WHERE subject_id=?", (subject_id,))
            count, done, avg_progress = cursor.fetchone()
            total_tasks += count or 0
            completed_tasks += done or 0
            avg_progress = avg_progress or 0
            subject_names.append(subject_name)
            progress_values.append(avg_progress)

        # Calculate overall stats
        overall_progress = sum(progress_values) / len(progress_values) if progress_values else 0
        subjects_count = len(subjects)

        # Update motivation message
        self.motivation_label.setText(self.get_motivational_message(overall_progress))

        # Create stat cards
        self.stats_layout.addWidget(
            self.create_stat_card("📚", "Total Subjects", subjects_count, "#667eea"),
            0, 0
        )
        self.stats_layout.addWidget(
            self.create_stat_card("📝", "Total Tasks", total_tasks, "#2196f3"),
            0, 1
        )
        self.stats_layout.addWidget(
            self.create_stat_card("✅", "Completed", completed_tasks, "#4caf50"),
            0, 2
        )
        self.stats_layout.addWidget(
            self.create_stat_card("📊", "Overall Progress", f"{int(overall_progress)}%", "#ff9800"),
            0, 3
        )

        # Add subject progress bars
        for subject_name, progress in zip(subject_names, progress_values):
            color = self.get_progress_color(progress)
            progress_widget = self.create_subject_progress_bar(subject_name, progress, color)
            self.subjects_layout.addWidget(progress_widget)

        conn.close()