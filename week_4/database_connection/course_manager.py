from database import create_connection

def add_course(name, unit):
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO courses (name, unit) VALUES (?, ?)", (name, unit))
    conn.commit()
    print(" Course added successfully.")
    conn.close()

def view_courses():
    conn = create_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM courses")
    rows = cursor.fetchall()
    conn.close()
    return rows

