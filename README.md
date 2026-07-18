# 🏥 Khyber Clinical CDSS

An AI-assisted Clinical Decision Support System (CDSS) developed using **Python**, **PyQt6**, and **SQLite** for patient examination, medical record management, and real-time clinical alert generation.

---

## 📌 Project Overview

Khyber Clinical CDSS is a desktop healthcare application designed to assist healthcare professionals in recording patient information and generating preliminary clinical recommendations based on vital signs.

The system provides:

- Secure role-based login system
- Administrative user management
- Patient medical record storage
- Blood pressure assessment
- Blood sugar assessment
- Clinical alert generation
- Examination history tracking
- SQLite database integration

---

## 🚀 Features

### 🔐 Authentication System
- Role-based login
- Doctor login
- Administrator login
- Secure user authentication

### 👨‍⚕️ Patient Examination Module
- Patient registration
- Medical history entry
- Symptoms recording
- Blood pressure recording
- Blood sugar recording

### 🤖 Clinical Decision Support
The system automatically evaluates patient vital signs and generates alerts such as:

- Normal Condition
- Hypertension
- Hypertension Crisis
- Diabetes Warning
- Critical Diabetes

### 👨‍💼 Administrative Dashboard
Administrators can:

- Create new system users
- Assign roles
- Manage doctor accounts
- View registered users

### 🗄 Database Management
- SQLite database backend
- Patient record storage
- Examination history maintenance
- User account management

---

## 🛠 Technologies Used

| Technology | Purpose |
|------------|----------|
| Python | Core Application Logic |
| PyQt6 | Desktop GUI Development |
| SQLite | Database Management |
| Object-Oriented Programming | System Architecture |

---

## 💡 Skills Demonstrated

- Python Programming
- Desktop Application Development
- PyQt6 GUI Design
- SQLite Database Management
- Object-Oriented Programming (OOP)
- Authentication & Authorization
- CRUD Operations
- Clinical Decision Support Systems
- Software Design
- Database Integration
- Problem Solving
- User Interface Design

---
## 📂 Project Structure

```text
Khyber_Clinical_CDSS/
│
├── main.py
├── login_window.py
├── dashboard_window.py
├── database_setup.py
├── cdss_database.db
├── requirements.txt
│
├── login-screen.png.jpeg
├── admin-dashboard.png.jpeg
├── patient-assessment.png.jpeg
└── clinical-alerts.png.jpeg
```

---

## ⚙️ Installation

### Clone Repository

```bash
git clone https://github.com/aimnkhan/khyber-clinical-cdss.git
```

### Open Project

```bash
cd khyber-clinical-cdss
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
python main.py
```

---

## 📸 Screenshots

### Login Screen

![Login Screen](login-screen.png.jpeg)

---

### Administrative Dashboard

![Admin Dashboard](admin-dashboard.png.jpeg)

---

### Patient Assessment Panel

![Patient Assessment](patient-assessment.png.jpeg)

---

### Clinical Alert System

![Clinical Alert](clinical-alerts.png.jpeg)

---

## 🧠 Clinical Rules Implemented

### Blood Pressure Analysis

| Condition | BP Range |
|------------|-----------|
| Normal | < 140/90 |
| Hypertension | ≥ 140/90 |
| Hypertension Crisis | Severe elevation |

### Blood Sugar Analysis

| Condition | Sugar Level |
|------------|--------------|
| Normal | < 140 mg/dL |
| Diabetes Warning | 140–199 mg/dL |
| Critical Diabetes | ≥ 200 mg/dL |

---

## 🎯 Learning Outcomes

This project demonstrates:

- Python Desktop Application Development
- PyQt6 GUI Design
- SQLite Database Integration
- Object-Oriented Programming
- Healthcare Information Systems
- Clinical Decision Support Logic
- CRUD Operations
- Authentication Systems

---

## 🔮 Future Improvements

- Machine Learning based disease prediction
- Patient search functionality
- PDF medical report generation
- Doctor activity logs
- Data visualization dashboard
- Cloud database integration
- Multi-user network support

---

## 👨‍💻 Author

**Ummie Aiman**  
Bachelor of Computer Science  
Edwardes College Peshawar

GitHub: https://github.com/aimnkhan

---

## 📄 License

This project is developed for educational and academic purposes.
