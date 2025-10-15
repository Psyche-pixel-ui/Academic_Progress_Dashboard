import sys
import sqlite3
from PyQt6.QtWidgets import (
    QApplication, QMainWindow, QWidget, QVBoxLayout,
    QTabWidget, QLabel, QHBoxLayout, QPushButton
)
from PyQt6.QtCore import Qt
from PyQt6.QtGui import QFont, QIcon

# Import your existing modules
from features.students.view import LoginDialog
from student_tab import StudentTab  # Your existing class

DB_PATH = "core/academic_progress.db"


class DashboardTab(QWidget):
    """Dashboard showing student overview"""

    def __init__(self, student_name, student_id):
        super().__init__()
        self.student_name = student_name
        self.student_id = student_id
        self.setup_ui()

    def setup_ui(self):
        layout = QVBoxLayout()
        layout.setContentsMargins(40, 40, 40, 40)
        layout.setSpacing(20)

        # Welcome header
        welcome_label = QLabel(f"Welcome, {self.student_name}!")
        welcome_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Bold))
        welcome_label.setStyleSheet("color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(welcome_label)

        # Student ID
        id_label = QLabel(f"Student ID: {self.student_id}")
        id_label.setFont(QFont("Segoe UI", 14))
        id_label.setStyleSheet("color: #7f8c8d; margin-bottom: 20px;")
        layout.addWidget(id_label)

        # Stats cards container
        stats_container = QHBoxLayout()
        stats_container.setSpacing(20)

        # Create stat cards
        self.create_stat_card(stats_container, "📚", "Total Tasks", "0", "#3498db")
        self.create_stat_card(stats_container, "✅", "Completed", "0", "#2ecc71")
        self.create_stat_card(stats_container, "⏳", "In Progress", "0", "#f39c12")
        self.create_stat_card(stats_container, "📊", "Overall Progress", "0%", "#9b59b6")

        layout.addLayout(stats_container)
        layout.addStretch()

        self.setLayout(layout)

    def create_stat_card(self, parent_layout, icon, title, value, color):
        """Create a statistics card"""
        card = QWidget()
        card.setStyleSheet(f"""
            QWidget {{
                background-color: white;
                border-radius: 15px;
                border: 2px solid {color};
            }}
        """)
        card.setMinimumHeight(150)

        card_layout = QVBoxLayout()
        card_layout.setContentsMargins(20, 20, 20, 20)
        card_layout.setSpacing(10)

        # Icon
        icon_label = QLabel(icon)
        icon_label.setFont(QFont("Segoe UI", 36))
        icon_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        card_layout.addWidget(icon_label)

        # Value
        value_label = QLabel(value)
        value_label.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        value_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        value_label.setStyleSheet(f"color: {color};")
        card_layout.addWidget(value_label)

        # Title
        title_label = QLabel(title)
        title_label.setFont(QFont("Segoe UI", 12))
        title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title_label.setStyleSheet("color: #7f8c8d;")
        card_layout.addWidget(title_label)

        card.setLayout(card_layout)
        parent_layout.addWidget(card)

    def update_stats(self, stats):
        """Update dashboard statistics"""
        # This will be called from StudentsTab to update the dashboard
        pass


class MainWindow(QMainWindow):
    def __init__(self, student_name, student_id):
        super().__init__()
        self.student_name = student_name
        self.student_id = student_id

        self.setWindowTitle("UM Academic Progress System")
        self.setMinimumSize(1200, 800)

        # Center window on screen
        screen = QApplication.primaryScreen().geometry()
        self.setGeometry(
            (screen.width() - 1200) // 2,
            (screen.height() - 800) // 2,
            1200, 800
        )

        self.setup_ui()

    def setup_ui(self):
        # Main widget
        main_widget = QWidget()
        self.setCentralWidget(main_widget)

        # Main layout
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        main_layout.setSpacing(0)

        # Header
        header = self.create_header()
        main_layout.addWidget(header)

        # Tab widget
        self.tabs = QTabWidget()
        self.tabs.setStyleSheet("""
            QTabWidget::pane {
                border: none;
                background-color: #ecf0f1;
            }
            QTabBar::tab {
                background-color: #bdc3c7;
                color: #2c3e50;
                padding: 15px 30px;
                margin-right: 2px;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
                font-weight: bold;
                font-size: 16px;
                min-width: 120px;
            }
            QTabBar::tab:selected {
                background-color: #3498db;
                color: white;
            }
            QTabBar::tab:hover {
                background-color: #95a5a6;
                color: white;
            }
        """)

        # Create tabs
        self.dashboard_tab = DashboardTab(self.student_name, self.student_id)
        self.student_tab = StudentTab(self.update_dashboard)

        # Add tabs with updated names
        self.tabs.addTab(self.dashboard_tab, "Dashboard")
        self.tabs.addTab(self.student_tab, "Student")  # Changed from "Students" to "Student"

        main_layout.addWidget(self.tabs)

        main_widget.setLayout(main_layout)

        # Apply global stylesheet
        self.setStyleSheet("""
            QMainWindow {
                background-color: #ecf0f1;
            }
        """)

    def create_header(self):
        """Create the header with logo and user info"""
        header = QWidget()
        header.setStyleSheet("""
            QWidget {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8B0000, stop:1 #A52A2A);
                border: none;
            }
        """)
        header.setFixedHeight(80)

        header_layout = QHBoxLayout()
        header_layout.setContentsMargins(30, 0, 30, 0)

        # Logo and title
        logo_layout = QHBoxLayout()
        logo_layout.setSpacing(15)

        logo_label = QLabel("UM")
        logo_label.setFont(QFont("Segoe UI", 28, QFont.Weight.Black))
        logo_label.setStyleSheet("color: white;")
        logo_layout.addWidget(logo_label)

        title_layout = QVBoxLayout()
        title_layout.setSpacing(0)

        title_label = QLabel("Academic Progress System")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Weight.Bold))
        title_label.setStyleSheet("color: white;")
        title_layout.addWidget(title_label)

        subtitle_label = QLabel("University of Mindanao")
        subtitle_label.setFont(QFont("Segoe UI", 10))
        subtitle_label.setStyleSheet("color: rgba(255, 255, 255, 0.9);")
        title_layout.addWidget(subtitle_label)

        logo_layout.addLayout(title_layout)
        header_layout.addLayout(logo_layout)

        header_layout.addStretch()

        # User info and logout
        user_layout = QHBoxLayout()
        user_layout.setSpacing(20)

        user_info = QLabel(f"👤 {self.student_name}")
        user_info.setFont(QFont("Segoe UI", 13, QFont.Weight.DemiBold))
        user_info.setStyleSheet("color: white;")
        user_layout.addWidget(user_info)

        logout_btn = QPushButton("Logout")
        logout_btn.setFont(QFont("Segoe UI", 11, QFont.Weight.Bold))
        logout_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        logout_btn.clicked.connect(self.logout)
        logout_btn.setStyleSheet("""
            QPushButton {
                background-color: rgba(255, 255, 255, 0.2);
                color: white;
                border: 2px solid white;
                border-radius: 8px;
                padding: 8px 20px;
            }
            QPushButton:hover {
                background-color: rgba(255, 255, 255, 0.3);
            }
            QPushButton:pressed {
                background-color: rgba(255, 255, 255, 0.1);
            }
        """)
        user_layout.addWidget(logout_btn)

        header_layout.addLayout(user_layout)
        header.setLayout(header_layout)

        return header

    def update_dashboard(self, stats):
        """Callback to update dashboard from StudentsTab"""
        self.dashboard_tab.update_stats(stats)

    def logout(self):
        """Handle logout"""
        self.close()
        # Reopen login dialog
        login = LoginDialog()
        if login.exec():
            new_window = MainWindow(login.authenticated_student_name, login.authenticated_student_id)
            new_window.show()


def main():
    app = QApplication(sys.argv)

    # Set application-wide font
    app.setFont(QFont("Segoe UI", 10))

    # Show login dialog first
    login = LoginDialog()
    if login.exec():
        window = MainWindow(login.authenticated_student_name, login.authenticated_student_id)
        window.show()
        sys.exit(app.exec())
    else:
        sys.exit(0)


if __name__ == "__main__":
    main()