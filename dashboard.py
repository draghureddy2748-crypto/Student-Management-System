import tkinter as tk
import os


def open_student():
    os.system("python student.py")


def open_attendance():
    os.system("python attendance.py")


def open_marks():
    os.system("python marks.py")


root = tk.Tk()
root.title("Dashboard")
root.geometry("500x400")


tk.Label(
    root,
    text="Student Management Dashboard",
    font=("Arial", 18, "bold")
).pack(pady=30)


tk.Button(
    root,
    text="Open Student Management",
    width=30,
    command=open_student
).pack(pady=10)


tk.Button(
    root,
    text="Open Attendance Management",
    width=30,
    command=open_attendance
).pack(pady=10)


tk.Button(
    root,
    text="Open Marks Management",
    width=30,
    command=open_marks
).pack(pady=10)


tk.Button(
    root,
    text="Exit",
    width=30,
    command=root.destroy
).pack(pady=20)


root.mainloop()