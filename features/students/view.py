import os
import sqlite3
from PyQt6.QtWidgets import (
    QDialog, QVBoxLayout, QHBoxLayout, QLabel, QLineEdit,
    QPushButton, QCheckBox, QMessageBox, QFrame
)
from PyQt6.QtGui import QFont
from PyQt6.QtCore import Qt

DB_PATH = "core/academic_progress.db"
REMEMBER_FILE = "remember_me.txt"


# -----------------------------
# Database Helper
# -----------------------------
def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE,
            name TEXT,
            password TEXT,
            course TEXT,
            year_level TEXT
        )
    """)
    conn.commit()
    conn.close()


init_db()


# -----------------------------
# Login Dialog
# -----------------------------
class LoginDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        self.authenticated_student_id = None
        self.authenticated_student_name = None

        self.setWindowTitle("UM Academic Progress - Login")
        self.resize(520, 640)
        self.setMinimumSize(500, 620)
        self.setMaximumWidth(700)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)

        self.setup_ui()
        self.load_remembered_id()

        # Auto-focus Student ID
        self.student_id_input.setFocus()

    def setup_ui(self):
        self.setStyleSheet("""
            QDialog { 
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                    stop:0 #8B0000, stop:0.5 #A52A2A, stop:1 #8B0000); 
            }
        """)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)

        login_frame = QFrame()
        login_frame.setStyleSheet("""
            QFrame { 
                background: white; 
                border-radius: 20px;
                border: 1px solid rgba(0,0,0,0.08);
            }
        """)
        frame_layout = QVBoxLayout()
        frame_layout.setContentsMargins(40, 40, 40, 40)
        frame_layout.setSpacing(0)

        frame_layout.addSpacing(10)

        # Title Section
        title = QLabel("Student Portal")
        title.setFont(QFont("Segoe UI", 26, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #1a1a1a; letter-spacing: -0.5px;")
        frame_layout.addWidget(title)

        subtitle = QLabel("Academic Progress System")
        subtitle.setFont(QFont("Segoe UI", 12))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666666; margin-bottom: 0px;")
        frame_layout.addWidget(subtitle)

        frame_layout.addSpacing(28)

        # Student ID input
        id_label = QLabel("Student ID")
        id_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        id_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(id_label)

        self.student_id_input = QLineEdit()
        self.student_id_input.setPlaceholderText("Enter your student ID")
        self.apply_lineedit_style(self.student_id_input)
        frame_layout.addWidget(self.student_id_input)

        frame_layout.addSpacing(16)

        # Password input
        pwd_label = QLabel("Password")
        pwd_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        pwd_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(pwd_label)

        pwd_row = QHBoxLayout()
        pwd_row.setSpacing(8)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter your password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.apply_lineedit_style(self.password_input)

        self.show_password_btn = QPushButton("👁")
        self.show_password_btn.setCheckable(True)
        self.show_password_btn.setFixedSize(50, 50)
        self.show_password_btn.toggled.connect(self.toggle_password_visibility)
        self.show_password_btn.setStyleSheet("""
            QPushButton { 
                background: #f5f5f5;
                color: #555;
                border: 2px solid #e0e0e0;
                border-radius: 12px;
                font-size: 18px;
                font-weight: 600;
            }
            QPushButton:hover {
                background: #eeeeee;
                border: 2px solid #bdbdbd;
            }
            QPushButton:checked {
                background: #8B0000;
                color: white;
                border: 2px solid #8B0000;
            }
        """)

        pwd_row.addWidget(self.password_input)
        pwd_row.addWidget(self.show_password_btn)
        frame_layout.addLayout(pwd_row)

        frame_layout.addSpacing(4)

        # Error label
        self.error_label = QLabel("")
        self.error_label.setStyleSheet("color: #d32f2f; font-size: 12px; font-weight: 500;")
        self.error_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.error_label.setMinimumHeight(20)
        frame_layout.addWidget(self.error_label)

        frame_layout.addSpacing(4)
        # Remember Me
        self.remember_me = QCheckBox("Remember my Student ID")
        self.remember_me.setFont(QFont("Segoe UI", 10))
        self.remember_me.setStyleSheet("""
            QCheckBox {
                color: #555555;
                spacing: 8px;
            }
            QCheckBox::indicator {
                width: 20px;
                height: 20px;
                border-radius: 4px;
                border: 2px solid #bdbdbd;
            }
            QCheckBox::indicator:checked {
                background: #8B0000;
                border: 2px solid #8B0000;
            }
        """)
        frame_layout.addWidget(self.remember_me)

        frame_layout.addSpacing(20)

        # Login Button
        self.login_button = QPushButton("Login")
        self.login_button.setMinimumHeight(52)
        self.login_button.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        self.login_button.clicked.connect(self.handle_login)
        self.login_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.login_button.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8B0000, stop:1 #A52A2A);
                color: white;
                border: none;
                border-radius: 12px;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #A52A2A, stop:1 #C41E3A);
            }
            QPushButton:pressed {
                background: #6B0000;
            }
        """)
        frame_layout.addWidget(self.login_button)

        frame_layout.addSpacing(12)
        # Register Button
        self.register_button = QPushButton("Create New Account")
        self.register_button.setMinimumHeight(52)
        self.register_button.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        self.register_button.clicked.connect(self.open_register_dialog)
        self.register_button.setCursor(Qt.CursorShape.PointingHandCursor)
        self.register_button.setStyleSheet("""
            QPushButton {
                background: white;
                color: #8B0000;
                border: 2px solid #8B0000;
                border-radius: 12px;
            }
            QPushButton:hover {
                background: #f8f8f8;
                border: 2px solid #A52A2A;
                color: #A52A2A;
            }
            QPushButton:pressed {
                background: #f0f0f0;
            }
        """)
        frame_layout.addWidget(self.register_button)

        login_frame.setLayout(frame_layout)
        main_layout.addWidget(login_frame)
        self.setLayout(main_layout)

        # Enter key login
        self.student_id_input.returnPressed.connect(self.handle_login)
        self.password_input.returnPressed.connect(self.handle_login)

    def apply_lineedit_style(self, lineedit):
        lineedit.setFont(QFont("Segoe UI", 13))
        lineedit.setMinimumHeight(50)
        lineedit.setStyleSheet("""
            QLineEdit { 
                padding: 12px 16px;
                border: 2px solid #e0e0e0;
                border-radius: 12px;
                background: #fafafa;
                color: #1a1a1a;
            }
            QLineEdit:focus { 
                border: 2px solid #8B0000;
                background: white;
            }
            QLineEdit::placeholder { 
                color: #999999;
            }
        """)

    def load_remembered_id(self):
        if os.path.exists(REMEMBER_FILE):
            with open(REMEMBER_FILE, "r") as f:
                student_id = f.read().strip()
                if student_id:
                    self.student_id_input.setText(student_id)
                    self.remember_me.setChecked(True)

    def save_remembered_id(self):
        if self.remember_me.isChecked():
            with open(REMEMBER_FILE, "w") as f:
                f.write(self.student_id_input.text().strip())
        elif os.path.exists(REMEMBER_FILE):
            os.remove(REMEMBER_FILE)

    def toggle_password_visibility(self, checked):
        self.password_input.setEchoMode(QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password)

    def handle_login(self):
        student_id = self.student_id_input.text().strip()
        password = self.password_input.text().strip()
        self.cursor.execute("SELECT id,name FROM students WHERE student_id=? AND password=?", (student_id, password))
        result = self.cursor.fetchone()
        if result:
            self.authenticated_student_id = result[0]
            self.authenticated_student_name = result[1]
            self.save_remembered_id()
            self.accept()
        else:
            self.error_label.setText("⚠ Invalid Student ID or password")

    def open_register_dialog(self):
        from sys import exc_info
        try:
            dialog = RegisterDialog(self)
            if dialog.exec():
                self.student_id_input.setText(dialog.student_id_input.text())
                self.password_input.setText(dialog.password_input.text())
                self.remember_me.setChecked(True)
                self.save_remembered_id()
        except Exception as e:
            print("RegisterDialog Error:", e, exc_info()[2])


class RegisterDialog(QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()

        self.setWindowTitle("UM Academic Progress - Register")
        self.resize(520, 700)
        self.setMinimumSize(500, 680)
        self.setMaximumWidth(700)
        self.setWindowFlag(Qt.WindowType.WindowContextHelpButtonHint, False)
        self.setup_ui()

    def setup_ui(self):
        self.setStyleSheet("""
            QDialog { 
                background: qlineargradient(x1:0, y1:0, x2:1, y2:1, 
                    stop:0 #8B0000, stop:0.5 #A52A2A, stop:1 #8B0000); 
            }
        """)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(30, 30, 30, 30)

        register_frame = QFrame()
        register_frame.setStyleSheet("""
            QFrame { 
                background: white; 
                border-radius: 20px;
                border: 1px solid rgba(0,0,0,0.08);
            }
        """)

        frame_layout = QVBoxLayout()
        frame_layout.setContentsMargins(40, 35, 40, 35)
        frame_layout.setSpacing(0)

        # Title
        title = QLabel("Create Account")
        title.setFont(QFont("Segoe UI", 24, QFont.Weight.Bold))
        title.setAlignment(Qt.AlignmentFlag.AlignCenter)
        title.setStyleSheet("color: #1a1a1a; letter-spacing: -0.5px;")
        frame_layout.addWidget(title)

        # Subtitle
        subtitle = QLabel("Register as a new UM student")
        subtitle.setFont(QFont("Segoe UI", 11))
        subtitle.setAlignment(Qt.AlignmentFlag.AlignCenter)
        subtitle.setStyleSheet("color: #666666;")
        frame_layout.addWidget(subtitle)

        frame_layout.addSpacing(24)

        # Student ID
        id_label = QLabel("Student ID")
        id_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        id_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(id_label)

        self.student_id_input = QLineEdit()
        self.student_id_input.setPlaceholderText("Enter student ID")
        self.apply_input_style(self.student_id_input)
        frame_layout.addWidget(self.student_id_input)

        frame_layout.addSpacing(12)

        # Full Name
        name_label = QLabel("Full Name")
        name_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        name_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(name_label)

        self.name_input = QLineEdit()
        self.name_input.setPlaceholderText("Enter full name")
        self.apply_input_style(self.name_input)
        frame_layout.addWidget(self.name_input)

        frame_layout.addSpacing(12)

        # Password
        pwd_label = QLabel("Password")
        pwd_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        pwd_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(pwd_label)

        pwd_layout = QHBoxLayout()
        pwd_layout.setSpacing(8)

        self.password_input = QLineEdit()
        self.password_input.setPlaceholderText("Enter password")
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        self.apply_input_style(self.password_input)
        pwd_layout.addWidget(self.password_input)

        self.show_password_btn = QPushButton("👁")
        self.show_password_btn.setCheckable(True)
        self.show_password_btn.setFixedSize(46, 46)
        self.show_password_btn.toggled.connect(self.toggle_password_visibility)
        self.show_password_btn.setStyleSheet("""
            QPushButton { 
                background: #f5f5f5;
                color: #555;
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                font-size: 16px;
            }
            QPushButton:hover {
                background: #eeeeee;
                border: 2px solid #bdbdbd;
            }
            QPushButton:checked {
                background: #8B0000;
                color: white;
                border: 2px solid #8B0000;
            }
        """)
        pwd_layout.addWidget(self.show_password_btn)

        frame_layout.addLayout(pwd_layout)

        frame_layout.addSpacing(12)

        # Course
        course_label = QLabel("Course")
        course_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        course_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(course_label)

        self.course_input = QLineEdit()
        self.course_input.setPlaceholderText("e.g., BS Computer Science")
        self.apply_input_style(self.course_input)
        frame_layout.addWidget(self.course_input)

        frame_layout.addSpacing(12)

        # Year Level
        year_label = QLabel("Year Level")
        year_label.setFont(QFont("Segoe UI", 11, QFont.Weight.DemiBold))
        year_label.setStyleSheet("color: #2d2d2d; margin-bottom: 4px;")
        frame_layout.addWidget(year_label)

        self.year_input = QLineEdit()
        self.year_input.setPlaceholderText("e.g., 1st Year")
        self.apply_input_style(self.year_input)
        frame_layout.addWidget(self.year_input)

        frame_layout.addSpacing(20)

        # Register button
        register_btn = QPushButton("Register Account")
        register_btn.setMinimumHeight(50)
        register_btn.setFont(QFont("Segoe UI", 13, QFont.Weight.Bold))
        register_btn.clicked.connect(self.handle_register)
        register_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        register_btn.setStyleSheet("""
            QPushButton {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #8B0000, stop:1 #A52A2A);
                color: white;
                border: none;
                border-radius: 12px;
                letter-spacing: 1px;
            }
            QPushButton:hover {
                background: qlineargradient(x1:0, y1:0, x2:1, y2:0,
                    stop:0 #A52A2A, stop:1 #C41E3A);
            }
            QPushButton:pressed {
                background: #6B0000;
            }
        """)
        frame_layout.addWidget(register_btn)

        frame_layout.addSpacing(25)

        # Cancel button
        cancel_btn = QPushButton("Cancel")
        cancel_btn.setMinimumHeight(50)
        cancel_btn.setFont(QFont("Segoe UI", 12, QFont.Weight.DemiBold))
        cancel_btn.setCursor(Qt.CursorShape.PointingHandCursor)
        cancel_btn.clicked.connect(self.reject)
        cancel_btn.setStyleSheet("""
            QPushButton {
                background: white;
                color: #8B0000;
                border: 2px solid #8B0000;
                border-radius: 12px;
            }
            QPushButton:hover {
                background: #f8f8f8;
                border: 2px solid #A52A2A;
                color: #A52A2A;
            }
            QPushButton:pressed {
                background: #f0f0f0;
            }
        """)
        frame_layout.addWidget(cancel_btn)

        register_frame.setLayout(frame_layout)
        main_layout.addWidget(register_frame)
        self.setLayout(main_layout)

    def apply_input_style(self, lineedit):
        lineedit.setFont(QFont("Segoe UI", 12))
        lineedit.setMinimumHeight(46)
        lineedit.setStyleSheet("""
            QLineEdit { 
                padding: 10px 14px;
                border: 2px solid #e0e0e0;
                border-radius: 10px;
                background: #fafafa;
                color: #1a1a1a;
            }
            QLineEdit:focus { 
                border: 2px solid #8B0000;
                background: white;
            }
            QLineEdit::placeholder { 
                color: #999999;
            }
        """)

    def toggle_password_visibility(self, checked):
        self.password_input.setEchoMode(QLineEdit.EchoMode.Normal if checked else QLineEdit.EchoMode.Password)

    def handle_register(self):
        student_id = self.student_id_input.text().strip()
        name = self.name_input.text().strip()
        password = self.password_input.text().strip()
        course = self.course_input.text().strip()
        year = self.year_input.text().strip()

        if not all([student_id, name, password, course, year]):
            QMessageBox.warning(self, "Incomplete", "Please fill in all fields.")
            return

        try:
            self.cursor.execute("""
                INSERT INTO students (student_id, name, password, course, year_level)
                VALUES (?, ?, ?, ?, ?)
            """, (student_id, name, password, course, year))
            self.conn.commit()
            QMessageBox.information(self, "Success", "Account created successfully!")
            self.accept()
        except sqlite3.IntegrityError:
            QMessageBox.warning(self, "Error", "That Student ID is already registered.")