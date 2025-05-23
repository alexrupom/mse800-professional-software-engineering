import sqlite3

def create_connection():
    conn = sqlite3.connect("users.db")
    return conn

def create_tables():
    conn = create_connection()
    cursor = conn.cursor()
    create_user_table(cursor)
    create_course_table(cursor)
    conn.commit()
    conn.close()

def create_user_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS users (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            email TEXT NOT NULL UNIQUE,
            course_id INTEGER
        )
    ''')

def create_course_table(cursor):
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS courses (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            unit TEXT NOT NULL
        )
    ''')
