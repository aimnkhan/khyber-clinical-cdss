import sqlite3


def setup_database():
    # Database file se connect karna (agar nahi bani toh khud ban jayegi)
    conn = sqlite3.connect('cdss_database.db')
    cursor = conn.cursor()

    # 1. USERS TABLE (For Login Roles)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            user_id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT UNIQUE NOT NULL,
            password TEXT NOT NULL,
            role TEXT NOT NULL
        )
    ''')

    # 2. PATIENTS TABLE (Basic Info)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS patients (
            patient_id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            age INTEGER NOT NULL,
            gender TEXT NOT NULL,
            medical_history TEXT
        )
    ''')

    # 3. CLINICAL DATA TABLE (Vitals & Symptoms)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS clinical_data (
            record_id INTEGER PRIMARY KEY AUTOINCREMENT,
            patient_id INTEGER,
            symptoms TEXT,
            blood_pressure TEXT,
            sugar_level INTEGER,
            FOREIGN KEY (patient_id) REFERENCES patients (patient_id)
        )
    ''')

    # 4. CDSS ALERTS TABLE (AI Decisions History)
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS cdss_alerts (
            alert_id INTEGER PRIMARY KEY AUTOINCREMENT,
            record_id INTEGER,
            alert_type TEXT,
            recommendation TEXT,
            FOREIGN KEY (record_id) REFERENCES clinical_data (record_id)
        )
    ''')

    # --- DEFAULT USERS INSERTION ---
    # Doctor Account Insert Karna
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES ('sadiakhan', 'pims123', 'Doctor')")

    # NAYA ADMIN ACCOUNT INSERT KARNA (Jo hume chahiye)
    cursor.execute("INSERT OR IGNORE INTO users (username, password, role) VALUES ('admin', 'admin123', 'Admin')")

    # Save changes and close connection
    conn.commit()
    conn.close()
    print("Database and Tables Setup Successfully with Admin & Doctor accounts!")


if __name__ == '__main__':
    setup_database()