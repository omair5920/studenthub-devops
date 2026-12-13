import os
import sqlite3
from contextlib import closing

from flask import Flask, render_template, request
from flask import redirect, url_for, flash


# Create Flask application
app = Flask(__name__)

# Application configuration
app.config["SECRET_KEY"] = os.getenv(
    "SECRET_KEY", "local-development-key"
)

app.config["DATABASE"] = os.getenv(
    "DATABASE_PATH", "students.db"
)


# Connect to SQLite database
def get_connection():
    connection = sqlite3.connect(app.config["DATABASE"])
    connection.row_factory = sqlite3.Row
    return connection


# Create students table
def initialize_database():
    with closing(get_connection()) as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS students (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                email TEXT NOT NULL UNIQUE COLLATE NOCASE,
                department TEXT NOT NULL,
                semester INTEGER NOT NULL
                    CHECK (semester BETWEEN 1 AND 8)
            )
        """)
        connection.commit()


# Validate student information
def get_student_data():
    name = request.form.get("name", "").strip()
    email = request.form.get("email", "").strip().lower()
    department = request.form.get("department", "").strip()
    semester = request.form.get("semester", "").strip()

    if not all([name, email, department, semester]):
        flash("Please complete all fields.", "error")
        return None
    if len(name) < 3:
        flash("Student name must contain at least 3 characters.", "error")
        return None
    if "@" not in email or "." not in email.split("@")[-1]:
        flash("Please enter a valid email address.", "error")
        return None

    if semester not in [str(i) for i in range(1, 9)]:
        flash("Semester must be between 1 and 8.", "error")
        return None

    return name, email, department, int(semester)


# READ - Display all students
@app.route("/")
def home():
    with closing(get_connection()) as connection:
        students = connection.execute(
            "SELECT * FROM students ORDER BY id DESC"
        ).fetchall()

    return render_template(
        "index.html",
        students=students,
        total_students=len(students)
    )


# CREATE - Add a new student
@app.route("/add", methods=["POST"])
def add_student():
    data = get_student_data()

    if data is None:
        return redirect(url_for("home"))

    try:
        with closing(get_connection()) as connection:
            connection.execute("""
                INSERT INTO students
                (name, email, department, semester)
                VALUES (?, ?, ?, ?)
            """, data)

            connection.commit()

        flash("Student registered successfully!", "success")

    except sqlite3.IntegrityError:
        flash("This email is already registered.", "error")

    return redirect(url_for("home"))


# UPDATE - Modify student information
@app.route("/update/<int:student_id>", methods=["POST"])
def update_student(student_id):
    data = get_student_data()

    if data is None:
        return redirect(url_for("home"))

    try:
        with closing(get_connection()) as connection:
            result = connection.execute("""
                UPDATE students
                SET name = ?,
                    email = ?,
                    department = ?,
                    semester = ?
                WHERE id = ?
            """, (*data, student_id))

            connection.commit()

            if result.rowcount > 0:
                flash("Student updated successfully!", "success")
            else:
                flash("Student record not found.", "error")

    except sqlite3.IntegrityError:
        flash("This email is already registered.", "error")

    return redirect(url_for("home"))


# DELETE - Remove a student
@app.route("/delete/<int:student_id>", methods=["POST"])
def delete_student(student_id):
    with closing(get_connection()) as connection:
        result = connection.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        connection.commit()

        if result.rowcount > 0:
            flash("Student deleted successfully!", "success")
        else:
            flash("Student record not found.", "error")

    return redirect(url_for("home"))


# Health check endpoint
@app.route("/health")
def health():
    return {
        "status": "healthy",
        "application": "Student Management System"
    }, 200


# Start the application
if __name__ == "__main__":
    initialize_database()

    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
