import tkinter as tk
from tkinter import messagebox
from db import connect_db
import re


def validate_inputs():
    name = entry_name.get().strip()
    age = entry_age.get().strip()
    gender = entry_gender.get().strip()
    phone = entry_phone.get().strip()
    email = entry_email.get().strip()
    dept_id = entry_department.get().strip()
    admission_date = entry_date.get().strip()

    # Name validation
    if not name.replace(" ", "").isalpha():
        messagebox.showerror(
            "Validation Error",
            "Name should contain only letters."
        )
        return False

    # Age validation
    if not age.isdigit() or int(age) <= 0:
        messagebox.showerror(
            "Validation Error",
            "Age must be a valid positive number."
        )
        return False

    # Gender validation
    if gender.lower() not in ["male", "female", "other"]:
        messagebox.showerror(
            "Validation Error",
            "Gender must be Male, Female, or Other."
        )
        return False

    # Phone validation
    if not phone.isdigit() or len(phone) != 10:
        messagebox.showerror(
            "Validation Error",
            "Phone number must be exactly 10 digits."
        )
        return False

    # Email validation
    if not re.match(r"^[a-zA-Z0-9._%+-]+@gmail\.com$", email):
        messagebox.showerror(
            "Validation Error",
            "Email must be a valid Gmail address ending with @gmail.com"
        )
        return False

    # Department validation
    if not dept_id.isdigit():
        messagebox.showerror(
            "Validation Error",
            "Department ID must be numeric."
        )
        return False

    # Date validation
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", admission_date):
        messagebox.showerror(
            "Validation Error",
            "Admission Date must be in YYYY-MM-DD format."
        )
        return False

    return True


def add_student():
    if not validate_inputs():
        return

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        INSERT INTO students
        (full_name, age, gender, phone, email, department_id, admission_date)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """

        values = (
            entry_name.get(),
            entry_age.get(),
            entry_gender.get(),
            entry_phone.get(),
            entry_email.get(),
            entry_department.get(),
            entry_date.get()
        )

        cursor.execute(query, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student Added Successfully!"
        )

        clear_fields()
        view_students()

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


def view_students():
    listbox.delete(0, tk.END)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute("""
            SELECT student_id, full_name, email
            FROM students
        """)

        rows = cursor.fetchall()

        for row in rows:
            listbox.insert(
                tk.END,
                f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]}"
            )

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def delete_student():
    selected = listbox.curselection()

    if not selected:
        messagebox.showerror(
            "Error",
            "Please select a student to delete."
        )
        return

    selected_text = listbox.get(selected[0])
    student_id = selected_text.split("|")[0].replace(
        "ID:", ""
    ).strip()

    try:
        conn = connect_db()
        cursor = conn.cursor()

        cursor.execute(
            "DELETE FROM students WHERE student_id = %s",
            (student_id,)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student Deleted Successfully!"
        )

        view_students()
        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def update_student():
    selected = listbox.curselection()

    if not selected:
        messagebox.showerror(
            "Error",
            "Please select a student to update."
        )
        return

    if not validate_inputs():
        return

    selected_text = listbox.get(selected[0])
    student_id = selected_text.split("|")[0].replace(
        "ID:", ""
    ).strip()

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        UPDATE students
        SET
            full_name=%s,
            age=%s,
            gender=%s,
            phone=%s,
            email=%s,
            department_id=%s,
            admission_date=%s
        WHERE student_id=%s
        """

        values = (
            entry_name.get(),
            entry_age.get(),
            entry_gender.get(),
            entry_phone.get(),
            entry_email.get(),
            entry_department.get(),
            entry_date.get(),
            student_id
        )

        cursor.execute(query, values)
        conn.commit()

        messagebox.showinfo(
            "Success",
            "Student Updated Successfully!"
        )

        clear_fields()
        view_students()

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def search_student():
    keyword = entry_name.get().strip()

    if not keyword:
        messagebox.showerror(
            "Error",
            "Enter student name to search."
        )
        return

    listbox.delete(0, tk.END)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        SELECT student_id, full_name, email
        FROM students
        WHERE full_name LIKE %s
        """

        cursor.execute(
            query,
            (f"%{keyword}%",)
        )

        rows = cursor.fetchall()

        if not rows:
            messagebox.showinfo(
                "Result",
                "No student found."
            )
            return

        for row in rows:
            listbox.insert(
                tk.END,
                f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]}"
            )

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def filter_by_department():
    dept_id = entry_department.get().strip()

    if not dept_id.isdigit():
        messagebox.showerror(
            "Validation Error",
            "Enter a valid Department ID."
        )
        return

    listbox.delete(0, tk.END)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        SELECT student_id, full_name, email
        FROM students
        WHERE department_id = %s
        """

        cursor.execute(
            query,
            (dept_id,)
        )

        rows = cursor.fetchall()

        if not rows:
            messagebox.showinfo(
                "Result",
                "No students found for this department."
            )
            return

        for row in rows:
            listbox.insert(
                tk.END,
                f"ID: {row[0]} | Name: {row[1]} | Email: {row[2]}"
            )

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def clear_fields():
    for entry in entries:
        entry.delete(0, tk.END)


# -------------------------
# GUI STARTS HERE
# -------------------------

root = tk.Tk()
root.title("Student Management System")
root.geometry("750x700")


tk.Label(
    root,
    text="Student Management System",
    font=("Arial", 18, "bold")
).pack(pady=10)


labels = [
    "Full Name",
    "Age",
    "Gender (Male/Female/Other)",
    "Phone (10 digits)",
    "Email (@gmail.com only)",
    "Department ID",
    "Admission Date (YYYY-MM-DD)"
]

entries = []

for label in labels:
    tk.Label(root, text=label).pack()

    entry = tk.Entry(
        root,
        width=40
    )

    entry.pack(pady=2)
    entries.append(entry)


entry_name = entries[0]
entry_age = entries[1]
entry_gender = entries[2]
entry_phone = entries[3]
entry_email = entries[4]
entry_department = entries[5]
entry_date = entries[6]


tk.Button(
    root,
    text="Add Student",
    command=add_student
).pack(pady=4)

tk.Button(
    root,
    text="View Students",
    command=view_students
).pack(pady=4)

tk.Button(
    root,
    text="Update Selected Student",
    command=update_student
).pack(pady=4)

tk.Button(
    root,
    text="Delete Selected Student",
    command=delete_student
).pack(pady=4)

tk.Button(
    root,
    text="Search Student by Name",
    command=search_student
).pack(pady=4)

tk.Button(
    root,
    text="Filter by Department",
    command=filter_by_department
).pack(pady=4)


listbox = tk.Listbox(
    root,
    width=90,
    height=12
)

listbox.pack(pady=20)


root.mainloop()