import sqlite3

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

def create_table():
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS students(
        id INTEGER PRIMARY KEY,
        name TEXT,
        age INTEGER,
        course TEXT
    )
    """)
    conn.commit()

def add_student(student):
    cursor.execute(
        "INSERT INTO students VALUES (?, ?, ?, ?)",
        (student.sid, student.name, student.age, student.course)
    )
    conn.commit()

def view_students():
    cursor.execute("SELECT * FROM students")
    return cursor.fetchall()

def update_student(sid, name):
    cursor.execute(
        "UPDATE students SET name=? WHERE id=?",
        (name, sid)
    )
    conn.commit()

def delete_student(sid):
    cursor.execute("DELETE FROM students WHERE id=?", (sid,))
    conn.commit()
