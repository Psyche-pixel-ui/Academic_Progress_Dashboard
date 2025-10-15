import sqlite3
from datetime import datetime
from PyQt6.QtWidgets import (
    QWidget, QVBoxLayout, QTabWidget, QTableWidget,
    QTableWidgetItem, QPushButton, QHBoxLayout, QHeaderView,
    QCheckBox, QLineEdit, QLabel, QComboBox, QMessageBox, QProgressBar,
    QDateEdit
)
from PyQt6.QtCore import Qt, QDate

DB_PATH = "core/academic_progress.db"


class StudentTab(QWidget):
    def __init__(self, update_dashboard_callback):
        super().__init__()
        self.update_dashboard_callback = update_dashboard_callback
        self.conn = sqlite3.connect(DB_PATH)
        self.cursor = self.conn.cursor()
        self.create_tables()

        self.layout = QVBoxLayout()
        self.subject_input = QLineEdit()
        self.subject_input.setPlaceholderText("Enter Subject Name (e.g., Math)")
        self.add_subject_btn = QPushButton("➕ Add Subject")
        self.add_subject_btn.clicked.connect(self.add_subject)
        self.add_subject_btn.setStyleSheet("""
            QPushButton {
                background-color: #27ae60;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #229954;
            }
            QPushButton:pressed {
                background-color: #1e8449;
            }
        """)

        self.layout.addWidget(QLabel("Subjects"))
        self.layout.addWidget(self.subject_input)
        self.layout.addWidget(self.add_subject_btn)

        self.tabs_container = QTabWidget()
        self.layout.addWidget(self.tabs_container)
        self.setLayout(self.layout)

        # Set background color and styling for the entire widget
        self.setStyleSheet("""
            QWidget {
                background-color: #ecf0f1;
                font-family: 'Segoe UI', Arial, sans-serif;
                font-size: 14px;
            }
            QTabWidget::pane {
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                background-color: white;
            }
            QTabBar::tab {
                background-color: #95a5a6;
                color: white;
                padding: 10px 20px;
                margin-right: 2px;
                border-top-left-radius: 5px;
                border-top-right-radius: 5px;
                font-weight: bold;
                font-size: 15px;
            }
            QTabBar::tab:selected {
                background-color: #3498db;
            }
            QTabBar::tab:hover {
                background-color: #7f8c8d;
            }
            QTableWidget {
                background-color: white;
                alternate-background-color: #f8f9fa;
                gridline-color: #dcdde1;
                border: 1px solid #bdc3c7;
                border-radius: 5px;
                font-size: 14px;
            }
            QTableWidget::item {
                padding: 10px;
                font-size: 14px;
            }
            QHeaderView::section {
                background-color: #34495e;
                color: white;
                padding: 8px;
                border: none;
                font-weight: bold;
                font-size: 15px;
            }
            QLineEdit {
                background-color: white;
                border: 2px solid #bdc3c7;
                border-radius: 5px;
                padding: 8px;
                font-size: 15px;
                min-height: 30px;
            }
            QLineEdit:focus {
                border: 2px solid #3498db;
            }
            QTableWidget::item {
                padding: 10px;
                font-size: 14px;
            }
            QComboBox {
                padding: 8px;
                font-size: 14px;
                min-height: 30px;
                font-weight: bold;
            }
            QCheckBox {
                spacing: 10px;
            }
            QLabel {
                color: #2c3e50;
                font-size: 18px;
                font-weight: bold;
                padding: 5px;
            }
        """)

        # Load subjects from DB
        for subject in self.get_subjects():
            self.create_subject_tab(subject)

    # ---------- DATABASE SETUP ----------
    def create_tables(self):
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS subjects (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_name TEXT UNIQUE
        )
        """)
        self.cursor.execute("""
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            subject_id INTEGER,
            category TEXT,
            title TEXT,
            due_date TEXT,
            remarks TEXT,
            done INTEGER DEFAULT 0,
            progress INTEGER DEFAULT 0,
            FOREIGN KEY (subject_id) REFERENCES subjects (id)
        )
        """)
        self.conn.commit()

    # ---------- SUBJECT HANDLING ----------
    def get_subjects(self):
        self.cursor.execute("SELECT subject_name FROM subjects")
        return [row[0] for row in self.cursor.fetchall()]

    def add_subject(self):
        subject_name = self.subject_input.text().strip()
        if subject_name and subject_name not in self.get_subjects():
            self.cursor.execute("INSERT INTO subjects (subject_name) VALUES (?)", (subject_name,))
            self.conn.commit()
            self.create_subject_tab(subject_name)
            self.subject_input.clear()
            self.update_dashboard_callback({})  # ← Updates dashboard

    def create_subject_tab(self, subject_name):
        subject_tab = QWidget()
        layout = QVBoxLayout()

        # ---------- Add delete subject button ----------
        delete_subject_btn = QPushButton(f"🗑 Delete {subject_name}")
        delete_subject_btn.clicked.connect(lambda: self.delete_subject(subject_name, subject_tab))
        delete_subject_btn.setStyleSheet("""
            QPushButton {
                background-color: #e74c3c;
                color: white;
                border: none;
                border-radius: 5px;
                padding: 8px;
                font-weight: bold;
                font-size: 14px;
            }
            QPushButton:hover {
                background-color: #c0392b;
            }
            QPushButton:pressed {
                background-color: #a93226;
            }
        """)
        layout.addWidget(delete_subject_btn)

        # ---------- Category tabs ----------
        category_tabs = QTabWidget()
        for category in self.categories():
            category_tabs.addTab(self.create_category_tab(subject_name, category), category)
        layout.addWidget(category_tabs)

        subject_tab.setLayout(layout)
        self.tabs_container.addTab(subject_tab, subject_name)

    # ---------- TASK HANDLING ----------
    def create_category_tab(self, subject, category_name):
        tab = QWidget()
        layout = QVBoxLayout()
        table = QTableWidget()
        table.setColumnCount(6)
        table.setHorizontalHeaderLabels(["Done", "Title/Topic", "Remarks", "Progress", "Status", "Delete"])
        table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        table.setRowHeight(0, 60)
        table.verticalHeader().setDefaultSectionSize(60)

        add_button = QPushButton(f"➕ Add {category_name}")
        add_button.clicked.connect(lambda: self.add_task_row(subject, category_name, table))
        layout.addWidget(table)
        layout.addWidget(add_button)
        tab.setLayout(layout)
        tab.table = table
        self.load_table_data(subject, category_name, table)
        return tab

    def add_task_row(self, subject, category, table):
        subject_id = self.get_subject_id(subject)
        row = table.rowCount()
        table.insertRow(row)

        # Checkbox
        checkbox = QCheckBox()
        checkbox.stateChanged.connect(lambda: self.save_task(subject, category, table))
        self._set_cell_widget(table, row, 0, checkbox)

        # Text fields
        title = QTableWidgetItem("New Task")
        remark = QTableWidgetItem("Remarks...")
        table.setItem(row, 1, title)
        table.setItem(row, 2, remark)

        # Progress dropdown
        progress_dropdown = QComboBox()
        progress_dropdown.addItems(["0%", "25%", "50%", "75%", "100%"])
        progress_dropdown.currentIndexChanged.connect(lambda _, r=row, t=table: self.update_progress_color(t, r))
        progress_dropdown.currentIndexChanged.connect(lambda: self.save_task(subject, category, table))
        self._set_cell_widget(table, row, 3, progress_dropdown)

        # Progress bar
        progress_bar = QProgressBar()
        progress_bar.setValue(0)
        progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self._set_cell_widget(table, row, 4, progress_bar)

        # Delete button
        delete_btn = QPushButton("🗑")
        delete_btn.clicked.connect(lambda _, r=row: self.delete_task(subject, category, table, r))
        self._set_cell_widget(table, row, 5, delete_btn)

        # Save to DB
        self.cursor.execute("""
            INSERT INTO tasks (subject_id, category, title, remarks, done, progress)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (subject_id, category, "New Task", "Remarks...", 0, 0))
        self.conn.commit()
        self.update_dashboard_callback({})  # ← Updates dashboard

    def load_table_data(self, subject, category, table):
        subject_id = self.get_subject_id(subject)
        self.cursor.execute(
            "SELECT id, title, remarks, done, progress FROM tasks WHERE subject_id=? AND category=?",
            (subject_id, category))
        for task_id, title, remarks, done, progress in self.cursor.fetchall():
            row = table.rowCount()
            table.insertRow(row)

            checkbox = QCheckBox()
            checkbox.setChecked(bool(done))
            checkbox.stateChanged.connect(lambda: self.save_task(subject, category, table))
            self._set_cell_widget(table, row, 0, checkbox)

            table.setItem(row, 1, QTableWidgetItem(title))
            table.setItem(row, 2, QTableWidgetItem(remarks))

            progress_dropdown = QComboBox()
            progress_dropdown.addItems(["0%", "25%", "50%", "75%", "100%"])
            progress_dropdown.setCurrentText(f"{progress}%")
            progress_dropdown.currentIndexChanged.connect(lambda _, r=row, t=table: self.update_progress_color(t, r))
            progress_dropdown.currentIndexChanged.connect(lambda: self.save_task(subject, category, table))
            self._set_cell_widget(table, row, 3, progress_dropdown)

            progress_bar = QProgressBar()
            progress_bar.setValue(progress)
            progress_bar.setAlignment(Qt.AlignmentFlag.AlignCenter)
            self._set_cell_widget(table, row, 4, progress_bar)

            delete_btn = QPushButton("🗑")
            delete_btn.clicked.connect(lambda _, r=row: self.delete_task(subject, category, table, r))
            self._set_cell_widget(table, row, 5, delete_btn)

            self.update_progress_color(table, row)

    # ---------- DATABASE HELPERS ----------
    def get_subject_id(self, subject_name):
        self.cursor.execute("SELECT id FROM subjects WHERE subject_name=?", (subject_name,))
        result = self.cursor.fetchone()
        if result:
            return result[0]
        self.cursor.execute("INSERT INTO subjects (subject_name) VALUES (?)", (subject_name,))
        self.conn.commit()
        return self.cursor.lastrowid

    def save_task(self, subject, category, table):
        subject_id = self.get_subject_id(subject)
        self.cursor.execute("DELETE FROM tasks WHERE subject_id=? AND category=?", (subject_id, category))
        for row in range(table.rowCount()):
            checkbox = table.cellWidget(row, 0).layout().itemAt(0).widget()
            done = 1 if checkbox.isChecked() else 0
            title = table.item(row, 1).text() if table.item(row, 1) else ""
            remarks = table.item(row, 2).text() if table.item(row, 2) else ""
            progress_dropdown = table.cellWidget(row, 3).layout().itemAt(0).widget()
            progress_value = int(progress_dropdown.currentText().replace("%", ""))
            self.cursor.execute("""
                INSERT INTO tasks (subject_id, category, title, remarks, done, progress)
                VALUES (?, ?, ?, ?, ?, ?)
            """, (subject_id, category, title, remarks, done, progress_value))
        self.conn.commit()
        self.update_dashboard_callback({})  # ← Updates dashboard

    # ---------- DELETE FUNCTIONS ----------
    def delete_task(self, subject, category, table, row):
        table.removeRow(row)
        self.save_task(subject, category, table)  # ← This calls update_dashboard_callback

    def delete_subject(self, subject_name, subject_tab):
        reply = QMessageBox.question(self, 'Delete Subject',
                                     f"Are you sure you want to delete {subject_name} and all its tasks?",
                                     QMessageBox.StandardButton.Yes | QMessageBox.StandardButton.No)
        if reply == QMessageBox.StandardButton.Yes:
            subject_id = self.get_subject_id(subject_name)
            self.cursor.execute("DELETE FROM tasks WHERE subject_id=?", (subject_id,))
            self.cursor.execute("DELETE FROM subjects WHERE id=?", (subject_id,))
            self.conn.commit()
            index = self.tabs_container.indexOf(subject_tab)
            self.tabs_container.removeTab(index)
            self.update_dashboard_callback({})  # ← Updates dashboard

    # ---------- PROGRESS COLORS ----------
    def update_progress_color(self, table, row):
        progress_dropdown = table.cellWidget(row, 3).layout().itemAt(0).widget()
        progress_bar = table.cellWidget(row, 4).layout().itemAt(0).widget()
        value = int(progress_dropdown.currentText().replace("%", ""))
        progress_bar.setValue(value)

        if value == 100:
            progress_bar.setStyleSheet("QProgressBar::chunk {background-color: #2ecc71;}")
        elif value >= 75:
            progress_bar.setStyleSheet("QProgressBar::chunk {background-color: #f1c40f;}")
        elif value >= 50:
            progress_bar.setStyleSheet("QProgressBar::chunk {background-color: #e67e22;}")
        else:
            progress_bar.setStyleSheet("QProgressBar::chunk {background-color: #e74c3c;}")

    def _set_cell_widget(self, table, row, col, widget):
        wrapper = QWidget()
        layout = QHBoxLayout(wrapper)
        layout.addWidget(widget)
        layout.setAlignment(Qt.AlignmentFlag.AlignCenter)
        layout.setContentsMargins(0, 0, 0, 0)
        table.setCellWidget(row, col, wrapper)

    @staticmethod
    def categories():
        return ["Assignments", "Projects", "Performance Tasks", "Exams"]