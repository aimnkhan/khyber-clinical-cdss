import sys
import os
import sqlite3

os.environ["QT_QUICK_BACKEND"] = "software"
os.environ["QT_OPENGL"] = "software"

from PyQt6.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit,
                             QPushButton, QVBoxLayout, QHBoxLayout, QComboBox,
                             QMessageBox, QStackedWidget, QMainWindow, QTableWidget, QTableWidgetItem, QHeaderView)
from PyQt6.QtCore import Qt


# --- 1. DOCTOR DASHBOARD SCREEN (With BP & Sugar History Columns) ---
class DoctorDashboard(QWidget):
    def __init__(self, username, parent=None):
        super().__init__(parent)
        self.username = username
        self.init_ui()
        self.load_patient_history()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # TOP BAR
        top_bar = QHBoxLayout()
        self.welcome_label = QLabel("welcome", self)
        self.welcome_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50;")
        top_bar.addWidget(self.welcome_label)
        top_bar.addStretch()

        self.logout_btn = QPushButton("Logout", self)
        self.logout_btn.setStyleSheet(
            "background-color: #e74c3c; color: white; padding: 5px 15px; font-weight: bold; border-radius: 4px;")
        self.logout_btn.clicked.connect(self.handle_logout)
        top_bar.addWidget(self.logout_btn)
        main_layout.addLayout(top_bar)

        self.info_label = QLabel("Patient Examination & Clinical Decision Support System Panel", self)
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.info_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #34495e; margin-bottom: 10px;")
        main_layout.addWidget(self.info_label)

        # SPLIT LAYOUT
        split_layout = QHBoxLayout()
        split_layout.setSpacing(20)

        # LEFT SIDE: FORM
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setSpacing(8)

        form_title = QLabel("Patient Medical Record Form", self)
        form_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #2980b9;")
        form_layout.addWidget(form_title)

        self.name_input = QLineEdit(self)
        self.name_input.setPlaceholderText("Patient Name")
        form_layout.addWidget(self.name_input)

        self.age_input = QLineEdit(self)
        self.age_input.setPlaceholderText("Age")
        form_layout.addWidget(self.age_input)

        self.gender_dropdown = QComboBox(self)
        self.gender_dropdown.addItems(["Male", "Female", "Other"])
        form_layout.addWidget(self.gender_dropdown)

        self.symptoms_input = QLineEdit(self)
        self.symptoms_input.setPlaceholderText("Symptoms / Medical Notes")
        form_layout.addWidget(self.symptoms_input)

        self.bp_input = QLineEdit(self)
        self.bp_input.setPlaceholderText("Blood Pressure (e.g. 120/80)")
        form_layout.addWidget(self.bp_input)

        self.sugar_input = QLineEdit(self)
        self.sugar_input.setPlaceholderText("Sugar Level (mg/dL)")
        form_layout.addWidget(self.sugar_input)

        self.process_btn = QPushButton("Analyze & Save Patient Data", self)
        self.process_btn.setStyleSheet(
            "background-color: #2ecc71; color: white; font-size: 13px; padding: 8px; font-weight: bold; border-radius: 4px;")
        self.process_btn.clicked.connect(self.handle_analysis)
        form_layout.addWidget(self.process_btn)

        split_layout.addWidget(form_widget, stretch=1)

        # RIGHT SIDE: AI ALERTS
        ai_widget = QWidget()
        ai_widget.setStyleSheet("background-color: #f8f9fa; border: 1px solid #dcdde1; border-radius: 8px;")
        ai_layout = QVBoxLayout(ai_widget)

        ai_title = QLabel("CDSS AI Assistant Alerts", self)
        ai_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #e67e22; border: none;")
        ai_layout.addWidget(ai_title)

        self.alert_display = QLabel(
            "No active clinical data. Enter patient records on the left to generate real-time AI recommendations.",
            self)
        self.alert_display.setWordWrap(True)
        self.alert_display.setAlignment(Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        self.alert_display.setStyleSheet("font-size: 13px; color: #7f8c8d; border: none; margin-top: 10px;")
        ai_layout.addWidget(self.alert_display)

        ai_layout.addStretch()
        split_layout.addWidget(ai_widget, stretch=1)
        main_layout.addLayout(split_layout)

        # BOTTOM SIDE: TABLE (Updated with Blood Pressure Column)
        history_title = QLabel("Recent Patient Examination Logs (Database History)", self)
        history_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #2c3e50; margin-top: 10px;")
        main_layout.addWidget(history_title)

        self.history_table = QTableWidget(self)
        self.history_table.setColumnCount(7)  # Ab total 7 columns hain
        self.history_table.setHorizontalHeaderLabels(
            ["ID", "Name", "Age", "Gender", "Blood Pressure", "Sugar Level", "CDSS Status"])
        self.history_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.history_table.setStyleSheet("background-color: white; gridline-color: #dcdde1; border-radius: 4px;")
        main_layout.addWidget(self.history_table)

    def load_patient_history(self):
        conn = sqlite3.connect('cdss_database.db')
        cursor = conn.cursor()
        # Query mein blood_pressure bhi select kiya hai
        cursor.execute('''
            SELECT p.patient_id, p.name, p.age, p.gender, c.blood_pressure, c.sugar_level, a.alert_type 
            FROM patients p
            JOIN clinical_data c ON p.patient_id = c.patient_id
            JOIN cdss_alerts a ON c.record_id = a.record_id
            ORDER BY p.patient_id DESC
        ''')
        rows = cursor.fetchall()
        conn.close()

        self.history_table.setRowCount(0)
        for row_number, row_data in enumerate(rows):
            self.history_table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.history_table.setItem(row_number, column_number, QTableWidgetItem(str(data)))

    def handle_analysis(self):
        name = self.name_input.text().strip()
        age = self.age_input.text().strip()
        gender = self.gender_dropdown.currentText()
        symptoms = self.symptoms_input.text().strip()
        bp = self.bp_input.text().strip()
        sugar = self.sugar_input.text().strip()

        if not name or not age or not symptoms or not bp or not sugar:
            QMessageBox.warning(self, "Validation Error", "Please fill all fields before analyzing!")
            return

        try:
            age_val = int(age)
            sugar_val = int(sugar)

            ai_recommendation = ""
            alert_type = ""

            # Smart AI CDSS Category Logic
            if "/" in bp:
                try:
                    systolic = int(bp.split("/")[0])
                    if systolic >= 180:
                        alert_type = "🚨 HYPERTENSION CRISIS"
                        ai_recommendation = "High BP combined with neurological symptoms detected. High risk of Cardiovascular event! Advise absolute bed rest and immediate antihypertensive therapy."
                    elif sugar_val > 180:
                        alert_type = "🚨 CRITICAL DIABETES"
                        ai_recommendation = "High Sugar Level Detected! Immediate evaluation for Diabetes required."
                    elif sugar_val < 70:
                        alert_type = "⚠️ HYPOGLYCEMIA WARNING"
                        ai_recommendation = "Low Sugar Level! Administer fast-acting carbohydrates."
                    else:
                        alert_type = "✅ NORMAL"
                        ai_recommendation = "Clinical Metrics Stable. Routine checkup protocols apply."
                except ValueError:
                    pass
            else:
                if sugar_val > 180:
                    alert_type = "🚨 CRITICAL DIABETES"
                    ai_recommendation = "High Sugar Level/Diabetes protocols applied."
                else:
                    alert_type = "✅ NORMAL"
                    ai_recommendation = "Clinical Metrics Stable."

            conn = sqlite3.connect('cdss_database.db')
            cursor = conn.cursor()
            cursor.execute('INSERT INTO patients (name, age, gender, medical_history) VALUES (?, ?, ?, ?)',
                           (name, age_val, gender, symptoms))
            patient_id = cursor.lastrowid
            cursor.execute(
                'INSERT INTO clinical_data (patient_id, symptoms, blood_pressure, sugar_level) VALUES (?, ?, ?, ?)',
                (patient_id, symptoms, bp, sugar_val))
            record_id = cursor.lastrowid
            cursor.execute('INSERT INTO cdss_alerts (record_id, alert_type, recommendation) VALUES (?, ?, ?)',
                           (record_id, alert_type, ai_recommendation))
            conn.commit()
            conn.close()

            self.alert_display.setText(
                f"<b>Patient:</b> {name} ({age} Y/O, {gender})<br>"
                f"<b>BP:</b> {bp} | <b>Sugar:</b> {sugar_val} mg/dL<br><br>"
                f"<b>CDSS Status:</b> {alert_type}<br>"
                f"<b>Recommendation:</b> {ai_recommendation}"
            )

            QMessageBox.information(self, "Success", "Patient data analyzed and saved successfully!")

            self.name_input.clear()
            self.age_input.clear()
            self.symptoms_input.clear()
            self.bp_input.clear()
            self.sugar_input.clear()
            self.load_patient_history()

        except ValueError:
            QMessageBox.critical(self, "Input Error", "Please enter valid numbers for 'Age' and 'Sugar Level'!")

    def handle_logout(self):
        window_manager = self.window()
        if hasattr(window_manager, 'switch_to_login'):
            window_manager.switch_to_login()


# --- 2. ADMIN DASHBOARD SCREEN ---
class AdminDashboard(QWidget):
    def __init__(self, username, parent=None):
        super().__init__(parent)
        self.username = username
        self.init_ui()
        self.load_users_list()

    def init_ui(self):
        main_layout = QVBoxLayout(self)
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(15)

        # Top Bar
        top_bar = QHBoxLayout()
        self.welcome_label = QLabel("welcome (Administrator Mode)", self)
        self.welcome_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #c0392b;")
        top_bar.addWidget(self.welcome_label)
        top_bar.addStretch()

        self.logout_btn = QPushButton("Logout", self)
        self.logout_btn.setStyleSheet(
            "background-color: #e74c3c; color: white; padding: 5px 15px; font-weight: bold; border-radius: 4px;")
        self.logout_btn.clicked.connect(self.handle_logout)
        top_bar.addWidget(self.logout_btn)
        main_layout.addLayout(top_bar)

        self.info_label = QLabel("Khyber Clinical CDSS - Administrative Management Terminal", self)
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.info_label.setStyleSheet("font-size: 20px; font-weight: bold; color: #2c3e50; margin-bottom: 10px;")
        main_layout.addWidget(self.info_label)

        # Split Section
        split_layout = QHBoxLayout()
        split_layout.setSpacing(20)

        # Left Column: Add New User Form
        form_widget = QWidget()
        form_layout = QVBoxLayout(form_widget)
        form_layout.setSpacing(10)

        form_title = QLabel("Register New System User", self)
        form_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #8e44ad;")
        form_layout.addWidget(form_title)

        self.new_username = QLineEdit(self)
        self.new_username.setPlaceholderText("Create Username")
        form_layout.addWidget(self.new_username)

        self.new_password = QLineEdit(self)
        self.new_password.setPlaceholderText("Create Password")
        form_layout.addWidget(self.new_password)

        self.new_role = QComboBox(self)
        self.new_role.addItems(["Doctor", "Admin"])
        form_layout.addWidget(self.new_role)

        self.create_user_btn = QPushButton("Register User Account", self)
        self.create_user_btn.setStyleSheet(
            "background-color: #9b59b6; color: white; font-size: 13px; padding: 8px; font-weight: bold; border-radius: 4px;")
        self.create_user_btn.clicked.connect(self.handle_register_user)
        form_layout.addWidget(self.create_user_btn)
        form_layout.addStretch()

        split_layout.addWidget(form_widget, stretch=1)

        # Right Column: User Management View Grid
        table_widget = QWidget()
        table_layout = QVBoxLayout(table_widget)

        table_title = QLabel("Active Registered Accounts", self)
        table_title.setStyleSheet("font-size: 15px; font-weight: bold; color: #2c3e50;")
        table_layout.addWidget(table_title)

        self.users_table = QTableWidget(self)
        self.users_table.setColumnCount(3)
        self.users_table.setHorizontalHeaderLabels(["User ID", "Username", "Role Type"])
        self.users_table.horizontalHeader().setSectionResizeMode(QHeaderView.ResizeMode.Stretch)
        self.users_table.setStyleSheet("background-color: white; gridline-color: #dcdde1;")
        table_layout.addWidget(self.users_table)

        split_layout.addWidget(table_widget, stretch=2)
        main_layout.addLayout(split_layout)

    def load_users_list(self):
        conn = sqlite3.connect('cdss_database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT user_id, username, role FROM users ORDER BY user_id ASC")
        rows = cursor.fetchall()
        conn.close()

        self.users_table.setRowCount(0)
        for row_number, row_data in enumerate(rows):
            self.users_table.insertRow(row_number)
            for column_number, data in enumerate(row_data):
                self.users_table.setItem(row_number, column_number, QTableWidgetItem(str(data)))

    def handle_register_user(self):
        uname = self.new_username.text().strip()
        pwd = self.new_password.text().strip()
        role = self.new_role.currentText()

        if not uname or not pwd:
            QMessageBox.warning(self, "Input Error", "Please fill both Username and Password fields!")
            return

        try:
            conn = sqlite3.connect('cdss_database.db')
            cursor = conn.cursor()
            cursor.execute("INSERT INTO users (username, password, role) VALUES (?, ?, ?)", (uname, pwd, role))
            conn.commit()
            conn.close()

            QMessageBox.information(self, "Success", f"User '{uname}' registered successfully as {role}!")
            self.new_username.clear()
            self.new_password.clear()
            self.load_users_list()
        except sqlite3.IntegrityError:
            QMessageBox.critical(self, "Database Error", "Username already exists! Choose a unique username.")

    def handle_logout(self):
        window_manager = self.window()
        if hasattr(window_manager, 'switch_to_login'):
            window_manager.switch_to_login()


# --- 3. LOGIN SCREEN ---
class LoginWidget(QWidget):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.init_ui()

    def init_ui(self):
        layout = QVBoxLayout(self)
        layout.setSpacing(15)
        layout.setContentsMargins(30, 40, 30, 40)

        self.title_label = QLabel('Khyber Clinical CDSS', self)
        self.title_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.title_label.setStyleSheet("font-size: 22px; font-weight: bold; color: #2c3e50; margin-bottom: 10px;")
        layout.addWidget(self.title_label)

        self.role_dropdown = QComboBox(self)
        self.role_dropdown.addItems(['Doctor', 'Admin'])
        layout.addWidget(QLabel('Select Your Role:'))
        layout.addWidget(self.role_dropdown)

        self.username_input = QLineEdit(self)
        self.username_input.setPlaceholderText('Enter username')
        layout.addWidget(QLabel('Username:'))
        layout.addWidget(self.username_input)

        self.password_input = QLineEdit(self)
        self.password_input.setPlaceholderText('Enter password')
        self.password_input.setEchoMode(QLineEdit.EchoMode.Password)
        layout.addWidget(QLabel('Password:'))
        layout.addWidget(self.password_input)

        self.login_btn = QPushButton('Login', self)
        self.login_btn.setStyleSheet(
            "background-color: #3498db; color: white; font-size: 14px; padding: 10px; font-weight: bold;")
        self.login_btn.clicked.connect(self.handle_login)
        layout.addWidget(self.login_btn)
        layout.addStretch()

    def handle_login(self):
        selected_role = self.role_dropdown.currentText()
        username = self.username_input.text().strip()
        password = self.password_input.text().strip()

        conn = sqlite3.connect('cdss_database.db')
        cursor = conn.cursor()
        cursor.execute("SELECT * FROM users WHERE username=? AND password=? AND role=?",
                       (username, password, selected_role))
        user = cursor.fetchone()
        conn.close()

        if user:
            QMessageBox.information(self, 'Success', f'Welcome! Logged in as {selected_role}.')
            if selected_role == 'Admin':
                self.window().switch_to_admin_dashboard(username)
            else:
                self.window().switch_to_doctor_dashboard(username)
        else:
            QMessageBox.critical(self, 'Error', 'Invalid Username, Password, or Role!')


# --- 4. MAIN WINDOW CONTROLLER ---
class MainController(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle('Khyber Clinical CDSS')
        self.setMinimumSize(400, 500)

        self.stacked_widget = QStackedWidget()
        self.setCentralWidget(self.stacked_widget)

        self.login_screen = LoginWidget(self)
        self.stacked_widget.addWidget(self.login_screen)

    def switch_to_doctor_dashboard(self, username):
        self.dashboard_screen = DoctorDashboard(username, self)
        self.stacked_widget.addWidget(self.dashboard_screen)
        self.stacked_widget.setCurrentWidget(self.dashboard_screen)
        self.resize(950, 750)  # Width thodi barhai hai table columns ke liye

    def switch_to_admin_dashboard(self, username):
        self.admin_screen = AdminDashboard(username, self)
        self.stacked_widget.addWidget(self.admin_screen)
        self.stacked_widget.setCurrentWidget(self.admin_screen)
        self.resize(900, 600)

    def switch_to_login(self):
        self.stacked_widget.setCurrentIndex(0)
        self.resize(400, 500)


if __name__ == '__main__':
    app = QApplication(sys.argv)
    app.setStyle('Fusion')
    controller = MainController()
    controller.show()
    sys.exit(app.exec())