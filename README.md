# README.md

# Student Management System

A Python + MySQL based Student Management System built using Tkinter for GUI and MySQL for database management.

## Features

* Admin Login System
* Student Management (Add, View, Update, Delete)
* Search Student by Name
* Department-wise Filtering
* Attendance Management
* Marks Management
* Input Validation
* Dashboard Navigation System

## Tech Stack

* Python
* Tkinter
* MySQL
* MySQL Workbench
* VS Code

## Project Structure

student_management_system/
│
├── db.py
├── login.py
├── dashboard.py
├── student.py
├── attendance.py
├── marks.py
├── README.md
└── .gitignore

## Database Used

Database Name:

student_management_system

Main Tables:

* departments
* students
* attendance
* marks
* admin_login

## How to Run

### Step 1

Install required package:

pip install mysql-connector-python

### Step 2

Update your MySQL password inside:

db.py

Change:

password="your_mysql_password"

### Step 3

Run the project:

python login.py

## Default Login Credentials

Username: admin
Password: admin123

## Future Improvements

* Better UI Design
* Export to Excel/PDF
* Charts and Reports
* Student Photo Upload
* Password Encryption
* Result Percentage Calculator

## Author

Built for learning SQL + Python project development and mini project practice.
