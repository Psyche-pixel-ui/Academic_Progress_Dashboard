import sys
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QTabWidget
from features.students.view import LoginDialog  # Updated view.py
from dashboard_tab import DashboardTab
from student_tab import StudentTab

class MainWindow(QWidget):
    def __init__(self, student_name: str = ""):
        super().__init__()
        self.setWindowTitle("Academic Progress Dashboard")
        self.resize(1200, 700)

        layout = QVBoxLayout()
        self.tabs = QTabWidget()

        # Dashboard tab
        self.dashboard_tab = DashboardTab()
        self.dashboard_tab.set_student_name(student_name)  # Auto-update name
        self.dashboard_tab.update_dashboard({})  # Initial load

        # Students tab
        self.students_tab = StudentTab(update_dashboard_callback=self.dashboard_tab.update_dashboard)

        self.tabs.addTab(self.dashboard_tab, "Dashboard")
        self.tabs.addTab(self.students_tab, "Student")
        layout.addWidget(self.tabs)
        self.setLayout(layout)

if __name__ == "__main__":
    app = QApplication(sys.argv)

    # Show login dialog first
    login_dialog = LoginDialog()
    if login_dialog.exec():  # Login successful
        student_name = login_dialog.authenticated_student_name
        window = MainWindow(student_name=student_name)
        window.show()
        sys.exit(app.exec())
