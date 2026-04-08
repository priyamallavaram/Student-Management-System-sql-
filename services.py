from database import connect

def add_student(student):
    conn = connect()
    cursor = conn.cursor()

    try:
        cursor.execute("INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)",
                       (student.id, student.name, student.age,
                        student.course, student.marks, student.attendance))
        conn.commit()
        print("Student added successfully!")

    except Exception as e:
        print("Error:", e)

    finally:
        conn.close()


def view_students():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")
    data = cursor.fetchall()

    for s in data:
        print(s)

    conn.close()


def search_student(student_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students WHERE id=?", (student_id,))
    student = cursor.fetchone()

    if student:
        print("Found:", student)
    else:
        print("Not found")

    conn.close()


def update_name(student_id, name):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET name=? WHERE id=?", (name, student_id))
    conn.commit()
    print("Name updated!")
    conn.close()


def update_age(student_id, age):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET age=? WHERE id=?", (age, student_id))
    conn.commit()
    print("Age updated!")
    conn.close()


def update_course(student_id, course):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET course=? WHERE id=?", (course, student_id))
    conn.commit()
    print("Course updated!")
    conn.close()


def update_marks(student_id, marks):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET marks=? WHERE id=?", (marks, student_id))
    conn.commit()
    print("Marks updated!")
    conn.close()


def update_attendance(student_id, attendance):
    conn = connect()
    cursor = conn.cursor()
    cursor.execute("UPDATE students SET attendance=? WHERE id=?", (attendance, student_id))
    conn.commit()
    print("Attendance updated!")
    conn.close()


def delete_student(student_id):
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

    print("Deleted successfully!")

    conn.close()


def dashboard():
    conn = connect()
    cursor = conn.cursor()

    cursor.execute("SELECT COUNT(*) FROM students")
    total = cursor.fetchone()[0]

    cursor.execute("SELECT AVG(marks) FROM students")
    avg_marks = cursor.fetchone()[0]

    cursor.execute("SELECT name, MAX(marks) FROM students")
    top_student = cursor.fetchone()

    print("\nDASHBOARD")
    print("Total Students:", total)
    print("Average Marks:", avg_marks)
    print("Top Student:", top_student)

    conn.close()
