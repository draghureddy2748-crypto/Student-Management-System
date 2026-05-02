import tkinter as tk
from tkinter import messagebox
from db import connect_db

def login():
    username = entry_username.get()
    password = entry_password.get()

    conn = connect_db()
    cursor = conn.cursor()

    query = "SELECT * FROM admin_login WHERE username=%s AND password=%s"
    cursor.execute(query, (username, password))

    result = cursor.fetchone()

    if result:
        messagebox.showinfo("Success", "Login Successful!")
        root.destroy()
        import dashboard

    else:
        messagebox.showerror("Error", "Invalid Username or Password")

    conn.close()

root = tk.Tk()
root.title("Admin Login")
root.geometry("400x300")

tk.Label(root, text="Admin Login", font=("Arial", 18, "bold")).pack(pady=20)

tk.Label(root, text="Username").pack()
entry_username = tk.Entry(root)
entry_username.pack()

tk.Label(root, text="Password").pack()
entry_password = tk.Entry(root, show="*")
entry_password.pack()

tk.Button(root, text="Login", command=login).pack(pady=20)

root.mainloop()