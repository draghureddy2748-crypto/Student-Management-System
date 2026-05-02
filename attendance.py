import tkinter as tk
from tkinter import messagebox
from db import connect_db
import re


def validate_attendance():
    student_id = entry_student_id.get().strip()
    attendance_date = entry_date.get().strip()
    status = entry_status.get().strip().lower()

    # Student ID validation
    if not student_id.isdigit():
        messagebox.showerror(
            "Validation Error",
            "Student ID must be numeric."
        )
        return False

    # Date validation
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", attendance_date):
        messagebox.showerror(
            "Validation Error",
            "Date must be in YYYY-MM-DD format."
        )
        return False

    # Status validation
    if status not in ["present", "absent"]:
        messagebox.showerror(
            "Validation Error",
            "Status must be Present or Absent."
        )
        return False

    return True


def mark_attendance():
    if not validate_attendance():
        return

    student_id = entry_student_id.get().strip()
    attendance_date = entry_date.get().strip()
    status = entry_status.get().strip().capitalize()

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        INSERT INTO attendance
        (student_id, attendance_date, status)
        VALUES (%s, %s, %s)
        """

        cursor.execute(
            query,
            (student_id, attendance_date, status)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Attendance Marked Successfully!"
        )

        clear_fields()
        view_attendance()

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


def view_attendance():
    listbox.delete(0, tk.END)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        SELECT
            attendance_id,
            student_id,
            attendance_date,
            status
        FROM attendance
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        for row in rows:
            listbox.insert(
                tk.END,
                f"Attendance ID: {row[0]} | "
                f"Student ID: {row[1]} | "
                f"Date: {row[2]} | "
                f"Status: {row[3]}"
            )

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def clear_fields():
    entry_student_id.delete(0, tk.END)
    entry_date.delete(0, tk.END)
    entry_status.delete(0, tk.END)


# -------------------------
# GUI STARTS HERE
# -------------------------

root = tk.Tk()
root.title("Attendance Management")
root.geometry("750x600")


tk.Label(
    root,
    text="Attendance Management",
    font=("Arial", 18, "bold")
).pack(pady=10)


tk.Label(root, text="Student ID").pack()
entry_student_id = tk.Entry(
    root,
    width=35
)
entry_student_id.pack(pady=2)


tk.Label(
    root,
    text="Attendance Date (YYYY-MM-DD)"
).pack()

entry_date = tk.Entry(
    root,
    width=35
)
entry_date.pack(pady=2)


tk.Label(
    root,
    text="Status (Present / Absent)"
).pack()

entry_status = tk.Entry(
    root,
    width=35
)
entry_status.pack(pady=2)


tk.Button(
    root,
    text="Mark Attendance",
    command=mark_attendance
).pack(pady=8)


tk.Button(
    root,
    text="View Attendance",
    command=view_attendance
).pack(pady=8)


listbox = tk.Listbox(
    root,
    width=100,
    height=15
)

listbox.pack(pady=20)


root.mainloop()