import sqlite3
import os
import datetime

DB_PATH = os.path.join(os.path.dirname(__file__), "attendance.db")

def init_db():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    
    # Students table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (
            id TEXT PRIMARY KEY,
            name TEXT NOT NULL,
            department TEXT
        )
    ''')
    
    # Attendance table
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS attendance (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT,
            date TEXT,
            time TEXT,
            status TEXT,
            FOREIGN KEY (student_id) REFERENCES students (id)
        )
    ''')
    
    conn.commit()
    conn.close()

def add_student(student_id, name, department="Unknown"):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT OR REPLACE INTO students (id, name, department)
        VALUES (?, ?, ?)
    ''', (student_id, name, department))
    conn.commit()
    conn.close()

def mark_attendance(student_id, status="Present"):
    now = datetime.datetime.now()
    date_str = now.strftime("%Y-%m-%d")
    time_str = now.strftime("%H:%M:%S")
    
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('''
        INSERT INTO attendance (student_id, date, time, status)
        VALUES (?, ?, ?, ?)
    ''', (student_id, date_str, time_str, status))
    conn.commit()
    conn.close()

def get_attendance_by_date(date_str):
    conn = sqlite3.connect(DB_PATH)
    # Join with students to get names in the log
    query = '''
        SELECT a.student_id, s.name, a.time, a.status
        FROM attendance a
        LEFT JOIN students s ON a.student_id = s.id
        WHERE a.date = ?
    '''
    import pandas as pd
    df = pd.read_sql_query(query, conn, params=(date_str,))
    conn.close()
    return df

def get_student_count():
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT COUNT(*) FROM students')
    count = cursor.fetchone()[0]
    conn.close()
    return count

def get_student_name(student_id):
    conn = sqlite3.connect(DB_PATH)
    cursor = conn.cursor()
    cursor.execute('SELECT name FROM students WHERE id = ?', (student_id,))
    result = cursor.fetchone()
    conn.close()
    return result[0] if result else "Unknown"

if __name__ == "__main__":
    init_db()
    print("Database initialized.")
