import sys
import os
from PyQt6.QtWidgets import (QApplication, QMainWindow, QWidget, QLabel,
                             QVBoxLayout, QHBoxLayout, QPushButton)
from PyQt6.QtCore import Qt


class DoctorDashboard(QMainWindow):
    def __init__(self, username):
        super().__init__()
        self.username = username
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle('Khyber Clinical CDSS - Doctor Dashboard')
        self.setGeometry(100, 100, 800, 600)

        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout(main_widget)

        top_bar = QHBoxLayout()
        self.welcome_label = QLabel(f"welcome", self)
        self.welcome_label.setStyleSheet("font-size: 18px; font-weight: bold; color: #2c3e50;")
        top_bar.addWidget(self.welcome_label)
        top_bar.addStretch()

        self.logout_btn = QPushButton("Logout", self)
        self.logout_btn.setStyleSheet("background-color: #e74c3c; color: white; padding: 5px 10px;")
        top_bar.addWidget(self.logout_btn)
        main_layout.addLayout(top_bar)

        self.info_label = QLabel("\nYahan Doctor Mareez ka checkup record enter karega aur AI alerts dekhega.", self)
        self.info_label.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.info_label.setStyleSheet("font-size: 16px; color: #7f8c8d;")
        main_layout.addWidget(self.info_label)

        main_layout.addStretch()


if __name__ == '__main__':
    app = QApplication(sys.argv)
    window = DoctorDashboard('doctor123')
    window.show()
    sys.exit(app.exec())