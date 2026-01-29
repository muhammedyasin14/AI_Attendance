import pandas as pd
import database
import os

def migrate():
    database.init_db()
    
    # Migrate students
    csv_path = "students.csv"
    if os.path.exists(csv_path):
        print(f"Migrating students from {csv_path}...")
        df = pd.read_csv(csv_path, dtype={"ID": str})
        for _, row in df.iterrows():
            database.add_student(str(row['ID']), row['Name'], row.get('Department', 'Unknown'))
        print(f"Migrated {len(df)} students.")
    
    # Migrate attendance (optional, from the current date sheet if it exists)
    excel_path = "attendance.xlsx"
    if os.path.exists(excel_path):
        print(f"Checking {excel_path} for existing records...")
        try:
            excel_data = pd.read_excel(excel_path, sheet_name=None)
            total_records = 0
            for date_str, df in excel_data.items():
                print(f"Migrating records for {date_str}...")
                for _, row in df.iterrows():
                    # Note: database.mark_attendance usually takes current time, 
                    # but for migration we might want to preserve the old time if possible.
                    # For simplicity, we'll just log them.
                    # We need a slightly modified mark_attendance for migration if we want historical data.
                    
                    conn = database.sqlite3.connect(database.DB_PATH)
                    cursor = conn.cursor()
                    cursor.execute('''
                        INSERT INTO attendance (student_id, date, time, status)
                        VALUES (?, ?, ?, ?)
                    ''', (str(row['ID']), date_str, str(row['Time']), row['Status']))
                    conn.commit()
                    conn.close()
                    total_records += 1
            print(f"Migrated {total_records} attendance records.")
        except Exception as e:
            print(f"Attendance migration skipped or failed: {e}")

if __name__ == "__main__":
    migrate()
    print("Migration complete.")
