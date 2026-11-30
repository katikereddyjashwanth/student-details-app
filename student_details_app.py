import streamlit as st
import pandas as pd
import sqlite3

st.set_page_config(page_title="Student Details", page_icon="🎓")

# Database connection
conn = sqlite3.connect("students.db")
cursor = conn.cursor()

# Create table
cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    name TEXT,
    roll TEXT UNIQUE,
    age INTEGER,
    gender TEXT,
    course TEXT,
    email TEXT
)
""")
conn.commit()

st.title("🎓 Student Details Application")
st.write("Student Registration Portal")

st.subheader("Student Registration")

with st.form("student_form"):

    name = st.text_input("Student Name")
    roll = st.text_input("Roll Number")
    age = st.number_input("Age", 1, 100, 20)
    gender = st.selectbox("Gender", ["Male", "Female", "Other"])
    course = st.selectbox("Course", ["MCA", "MBA", "BSc", "BCom"])
    email = st.text_input("Email")

    submit = st.form_submit_button("Register Student")

    if submit:
        if name.strip() and roll.strip() and email.strip():

            try:
                cursor.execute(
                    "INSERT INTO students VALUES (?, ?, ?, ?, ?, ?)",
                    (name, roll, age, gender, course, email)
                )

                conn.commit()
                st.success("Student registered successfully!")

            except sqlite3.IntegrityError:
                st.error("Roll Number already exists!")

        else:
            st.warning("Please fill all fields.")

st.divider()

st.subheader("📊 Student Dashboard")

df = pd.read_sql_query("SELECT * FROM students", conn)

st.metric("Total Students", len(df))

st.subheader("🔍 Search Student")

search = st.text_input("Enter Roll Number")

if search:
    result = df[df["roll"].str.contains(search, case=False)]

    if not result.empty:
        st.dataframe(result, use_container_width=True)
    else:
        st.warning("Student not found!")

st.subheader("📋 All Registered Students")

st.dataframe(df, use_container_width=True)

st.subheader("🗑️ Delete Student")

if not df.empty:
    selected_roll = st.selectbox(
        "Select Roll Number",
        df["roll"].tolist()
    )

    if st.button("Delete Student"):
        cursor.execute(
            "DELETE FROM students WHERE roll = ?",
            (selected_roll,)
        )
        conn.commit()
        st.success("Student deleted successfully!")
        st.rerun()

conn.close()