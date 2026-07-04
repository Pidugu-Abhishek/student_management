import sqlite3
from flask import Flask, render_template, request, redirect

app = Flask(__name__)

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students(
    student_id INTEGER PRIMARY KEY,
    name TEXT,
    age INTEGER,
    department TEXT,
    marks INTEGER
)
""")

conn.commit()
conn.close()

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/add", methods=["GET", "POST"])
def add_student():

    if request.method == "POST":

        student_id = request.form["student_id"]
        name = request.form["name"]
        age = request.form["age"]
        department = request.form["department"]
        marks = request.form["marks"]

        conn = sqlite3.connect("students.db")
        cursor = conn.cursor()

        cursor.execute("""
        INSERT INTO students(student_id, name, age, department, marks)
        VALUES (?, ?, ?, ?, ?)
        """, (student_id, name, age, department, marks))

        conn.commit()
        conn.close()

        return redirect("/view")
    return render_template("add_student.html")

@app.route("/view")
def view_students():

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    return render_template("view_students.html", students=students)

@app.route("/delete/<int:student_id>")
def delete_student(student_id):

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()

    cursor.execute("DELETE FROM students WHERE student_id = ?", (student_id,))

    conn.commit()
    conn.close()

    return redirect("/view")

@app.route("/update/<int:student_id>", methods=["GET", "POST"])
def update_student(student_id):

    conn = sqlite3.connect("students.db")
    cursor = conn.cursor()


    if request.method == "POST":
        name = request.form["name"]
        age = request.form["age"]
        department = request.form["department"]
        marks = request.form["marks"]

        cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, department = ?, marks = ?
        WHERE student_id = ?
        """, (name, age, department, marks, student_id))

        conn.commit()
        conn.close()

        return redirect("/view")

    cursor.execute(
        "SELECT * FROM students WHERE student_id = ?",
        (student_id,)
    )

    student = cursor.fetchone()

    conn.close()

    return render_template(
        "update_student.html",
        student=student
    )


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

