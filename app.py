
import streamlit as st
import sqlite3
import pandas as pd

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    age INTEGER,
    course TEXT,
    email TEXT
)
""")
conn.commit()

# Page configuration
st.set_page_config(page_title="Student Management System",
                   page_icon="🎓")

st.title("🎓 Student Record Management System")
st.write("Manage Student Records using CRUD Operations")

# Sidebar menu
menu = st.sidebar.selectbox(
    "Select Operation",
    ["Add Student", "View Students",
     "Update Student", "Delete Student"]
)

# CREATE
if menu == "Add Student":
    st.header("Add New Student")

    name = st.text_input("Student Name")
    age = st.number_input("Age", min_value=1, max_value=100)
    course = st.text_input("Course")
    email = st.text_input("Email")

    if st.button("Add Student"):
        if name and course and email:
            cursor.execute(
                "INSERT INTO students (name, age, course, email) VALUES (?, ?, ?, ?)",
                (name, age, course, email)
            )
            conn.commit()
            st.success("Student Added Successfully!")
        else:
            st.warning("Please fill all fields.")

# READ
elif menu == "View Students":
    st.header("All Student Records")

    df = pd.read_sql_query(
        "SELECT * FROM students", conn
    )

    if not df.empty:
        st.dataframe(df, use_container_width=True)
    else:
        st.info("No student records found.")

# UPDATE
elif menu == "Update Student":
    st.header("Update Student Details")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        student_ids = [s[0] for s in students]

        selected_id = st.selectbox(
            "Select Student ID", student_ids
        )

        cursor.execute(
            "SELECT * FROM students WHERE id=?",
            (selected_id,)
        )
        student = cursor.fetchone()

        name = st.text_input("Name", student[1])
        age = st.number_input(
            "Age", min_value=1, max_value=100,
            value=student[2]
        )
        course = st.text_input("Course", student[3])
        email = st.text_input("Email", student[4])

        if st.button("Update Student"):
            cursor.execute("""
                UPDATE students
                SET name=?, age=?, course=?, email=?
                WHERE id=?
            """, (name, age, course, email, selected_id))

            conn.commit()
            st.success("Student Updated Successfully!")
    else:
        st.info("No students available to update.")

# DELETE
elif menu == "Delete Student":
    st.header("Delete Student Record")

    cursor.execute("SELECT * FROM students")
    students = cursor.fetchall()

    if students:
        student_ids = [s[0] for s in students]

        selected_id = st.selectbox(
            "Select Student ID", student_ids
        )

        if st.button("Delete Student"):
            cursor.execute(
                "DELETE FROM students WHERE id=?",
                (selected_id,)
            )
            conn.commit()
            st.success("Student Deleted Successfully!")
    else:
        st.info("No students available to delete.")

# Close database connection
conn.close()
