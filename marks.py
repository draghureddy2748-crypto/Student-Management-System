import tkinter as tk
from tkinter import messagebox
from db import connect_db


def validate_marks():
    student_id = entry_student_id.get().strip()
    subject = entry_subject.get().strip()
    marks = entry_marks.get().strip()
    total = entry_total.get().strip()

    # Student ID validation
    if not student_id.isdigit():
        messagebox.showerror(
            "Validation Error",
            "Student ID must be numeric."
        )
        return False

    # Subject validation
    if not subject.replace(" ", "").isalpha():
        messagebox.showerror(
            "Validation Error",
            "Subject name should contain only letters."
        )
        return False

    # Marks validation
    if not marks.isdigit() or not total.isdigit():
        messagebox.showerror(
            "Validation Error",
            "Marks and Total Marks must be numeric."
        )
        return False

    # Logical validation
    if int(marks) > int(total):
        messagebox.showerror(
            "Validation Error",
            "Marks Obtained cannot be greater than Total Marks."
        )
        return False

    return True


def add_marks():
    if not validate_marks():
        return

    student_id = entry_student_id.get().strip()
    subject = entry_subject.get().strip()
    marks = entry_marks.get().strip()
    total = entry_total.get().strip()

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        INSERT INTO marks
        (student_id, subject_name, marks_obtained, total_marks)
        VALUES (%s, %s, %s, %s)
        """

        cursor.execute(
            query,
            (student_id, subject, marks, total)
        )

        conn.commit()

        messagebox.showinfo(
            "Success",
            "Marks Added Successfully!"
        )

        clear_fields()
        view_marks()

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Database Error",
            str(e)
        )


def view_marks():
    listbox.delete(0, tk.END)

    try:
        conn = connect_db()
        cursor = conn.cursor()

        query = """
        SELECT
            mark_id,
            student_id,
            subject_name,
            marks_obtained,
            total_marks
        FROM marks
        """

        cursor.execute(query)
        rows = cursor.fetchall()

        for row in rows:
            listbox.insert(
                tk.END,
                f"Mark ID: {row[0]} | "
                f"Student ID: {row[1]} | "
                f"Subject: {row[2]} | "
                f"Marks: {row[3]}/{row[4]}"
            )

        conn.close()

    except Exception as e:
        messagebox.showerror(
            "Error",
            str(e)
        )


def clear_fields():
    entry_student_id.delete(0, tk.END)
    entry_subject.delete(0, tk.END)
    entry_marks.delete(0, tk.END)
    entry_total.delete(0, tk.END)


# -------------------------
# GUI STARTS HERE
# -------------------------

root = tk.Tk()
root.title("Marks Management")
root.geometry("800x600")


tk.Label(
    root,
    text="Marks Management",
    font=("Arial", 18, "bold")
).pack(pady=10)


tk.Label(root, text="Student ID").pack()
entry_student_id = tk.Entry(
    root,
    width=35
)
entry_student_id.pack(pady=2)


tk.Label(root, text="Subject Name").pack()
entry_subject = tk.Entry(
    root,
    width=35
)
entry_subject.pack(pady=2)


tk.Label(root, text="Marks Obtained").pack()
entry_marks = tk.Entry(
    root,
    width=35
)
entry_marks.pack(pady=2)


tk.Label(root, text="Total Marks").pack()
entry_total = tk.Entry(
    root,
    width=35
)
entry_total.pack(pady=2)


tk.Button(
    root,
    text="Add Marks",
    command=add_marks
).pack(pady=8)


tk.Button(
    root,
    text="View Marks",
    command=view_marks
).pack(pady=8)


listbox = tk.Listbox(
    root,
    width=110,
    height=15
)

listbox.pack(pady=20)


root.mainloop()