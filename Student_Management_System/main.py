
import tkinter as tk
from tkinter import ttk, messagebox
import sqlite3
import re

# ================= DATABASE =================

conn = sqlite3.connect("students.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS students (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    age TEXT NOT NULL,
    course TEXT NOT NULL,
    email TEXT NOT NULL
)
""")
conn.commit()


# ================= MAIN WINDOW =================

root = tk.Tk()
root.title("Student Management System")
root.geometry("1100x750")
root.minsize(950, 650)
root.configure(bg="#EAF2F8")

# Main window layout
root.grid_columnconfigure(0, weight=1)
root.grid_rowconfigure(4, weight=1)


# ================= TITLE =================

title = tk.Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 22, "bold"),
    bg="#173B65",
    fg="white",
    pady=18
)
title.grid(row=0, column=0, sticky="ew")


subtitle = tk.Label(
    root,
    text="Manage Student Records Easily",
    font=("Arial", 11),
    bg="#EAF2F8",
    fg="#52677D"
)
subtitle.grid(row=1, column=0, pady=8)


# ================= STUDENT DETAILS =================

details_frame = tk.LabelFrame(
    root,
    text="Student Details",
    font=("Arial", 13, "bold"),
    bg="#EAF2F8",
    padx=15,
    pady=12
)
details_frame.grid(row=2, column=0, sticky="ew", padx=25, pady=8)

details_frame.grid_columnconfigure(1, weight=1)
details_frame.grid_columnconfigure(3, weight=1)

# Name
tk.Label(
    details_frame,
    text="Student Name:",
    bg="#EAF2F8",
    font=("Arial", 11)
).grid(row=0, column=0, padx=8, pady=8, sticky="w")

name_entry = tk.Entry(details_frame, font=("Arial", 11))
name_entry.grid(row=0, column=1, padx=8, pady=8, sticky="ew")

# Age
tk.Label(
    details_frame,
    text="Age:",
    bg="#EAF2F8",
    font=("Arial", 11)
).grid(row=0, column=2, padx=8, pady=8, sticky="w")

age_entry = tk.Entry(details_frame, font=("Arial", 11))
age_entry.grid(row=0, column=3, padx=8, pady=8, sticky="ew")

# Course
tk.Label(
    details_frame,
    text="Course:",
    bg="#EAF2F8",
    font=("Arial", 11)
).grid(row=1, column=0, padx=8, pady=8, sticky="w")

course_entry = tk.Entry(details_frame, font=("Arial", 11))
course_entry.grid(row=1, column=1, padx=8, pady=8, sticky="ew")

# Email
tk.Label(
    details_frame,
    text="Email:",
    bg="#EAF2F8",
    font=("Arial", 11)
).grid(row=1, column=2, padx=8, pady=8, sticky="w")

email_entry = tk.Entry(details_frame, font=("Arial", 11))
email_entry.grid(row=1, column=3, padx=8, pady=8, sticky="ew")


# ================= SEARCH =================

search_frame = tk.Frame(root, bg="#EAF2F8")
search_frame.grid(row=3, column=0, sticky="ew", padx=25, pady=8)

tk.Label(
    search_frame,
    text="Search Student:",
    font=("Arial", 11, "bold"),
    bg="#EAF2F8"
).pack(side="left", padx=5)

search_entry = tk.Entry(
    search_frame,
    width=35,
    font=("Arial", 11)
)
search_entry.pack(side="left", padx=8)


# ================= STUDENT TABLE =================

table_frame = tk.Frame(root, bg="#EAF2F8")
table_frame.grid(
    row=4,
    column=0,
    sticky="nsew",
    padx=25,
    pady=8
)

table_frame.grid_rowconfigure(0, weight=1)
table_frame.grid_columnconfigure(0, weight=1)

columns = ("ID", "Name", "Age", "Course", "Email")

style = ttk.Style()
style.theme_use("clam")

style.configure(
    "Treeview",
    font=("Arial", 10),
    rowheight=28,
    background="white",
    fieldbackground="white"
)

style.configure(
    "Treeview.Heading",
    font=("Arial", 10, "bold"),
    background="#173B65",
    foreground="white",
    padding=8
)

student_table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)

for column in columns:
    student_table.heading(column, text=column)
    student_table.column(column, width=180, anchor="center")

student_table.column("ID", width=60)

scrollbar = ttk.Scrollbar(
    table_frame,
    orient="vertical",
    command=student_table.yview
)

student_table.configure(yscrollcommand=scrollbar.set)

student_table.grid(row=0, column=0, sticky="nsew")
scrollbar.grid(row=0, column=1, sticky="ns")


# ================= CLEAR FIELDS =================

def clear_fields():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    search_entry.delete(0, tk.END)

    selected = student_table.selection()

    if selected:
        student_table.selection_remove(selected)

    name_entry.focus()


def clear_entries_only():
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    course_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)


# ================= VALIDATION =================

def validate_inputs():

    name = name_entry.get().strip()
    age = age_entry.get().strip()
    course = course_entry.get().strip()
    email = email_entry.get().strip()

    if not name or not age or not course or not email:
        messagebox.showwarning(
            "Warning",
            "Please fill all details!"
        )
        return None

    if not age.isdigit() or int(age) < 1 or int(age) > 120:
        messagebox.showwarning(
            "Invalid Age",
            "Enter a valid age between 1 and 120!"
        )
        return None

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        messagebox.showwarning(
            "Invalid Email",
            "Enter a valid email address!"
        )
        return None

    return name, age, course, email


# ================= LOAD STUDENTS =================

def load_students():

    student_table.delete(*student_table.get_children())

    cursor.execute("""
        SELECT id, name, age, course, email
        FROM students
        ORDER BY id
    """)

    records = cursor.fetchall()

    for record in records:
        student_table.insert("", "end", values=record)


# ================= ADD STUDENT =================

def add_student():

    details = validate_inputs()

    if details is None:
        return

    cursor.execute("""
        INSERT INTO students (name, age, course, email)
        VALUES (?, ?, ?, ?)
    """, details)

    conn.commit()

    load_students()
    clear_fields()

    messagebox.showinfo(
        "Success",
        "Student Added Successfully!"
    )


# ================= SELECT STUDENT =================

def select_student(event):

    selected = student_table.selection()

    if selected:
        values = student_table.item(selected[0], "values")

        clear_entries_only()

        name_entry.insert(0, values[1])
        age_entry.insert(0, values[2])
        course_entry.insert(0, values[3])
        email_entry.insert(0, values[4])


student_table.bind("<<TreeviewSelect>>", select_student)


# ================= UPDATE STUDENT =================

def update_student():

    selected = student_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student from the table!"
        )
        return

    details = validate_inputs()

    if details is None:
        return

    student_id = student_table.item(
        selected[0], "values"
    )[0]

    cursor.execute("""
        UPDATE students
        SET name = ?, age = ?, course = ?, email = ?
        WHERE id = ?
    """, (*details, student_id))

    conn.commit()

    load_students()
    clear_fields()

    messagebox.showinfo(
        "Success",
        "Student Updated Successfully!"
    )


# ================= DELETE STUDENT =================

def delete_student():

    selected = student_table.selection()

    if not selected:
        messagebox.showwarning(
            "Warning",
            "Please select a student!"
        )
        return

    student_id = student_table.item(
        selected[0], "values"
    )[0]

    confirm = messagebox.askyesno(
        "Confirm Delete",
        "Are you sure you want to delete this student?"
    )

    if confirm:

        cursor.execute(
            "DELETE FROM students WHERE id = ?",
            (student_id,)
        )

        conn.commit()

        load_students()
        clear_fields()

        messagebox.showinfo(
            "Success",
            "Student Deleted Successfully!"
        )


# ================= SEARCH STUDENT =================

def search_student():

    search_name = search_entry.get().strip().lower()

    if not search_name:
        messagebox.showwarning(
            "Warning",
            "Please enter a student name!"
        )
        return

    found = False

    for item in student_table.get_children():

        values = student_table.item(item, "values")

        if search_name in values[1].lower():

            student_table.selection_set(item)
            student_table.focus(item)
            student_table.see(item)

            found = True
            break

    if not found:
        messagebox.showinfo(
            "Search Result",
            "Student Not Found!"
        )


# ================= SHOW ALL STUDENTS =================

def show_all_students():
    search_entry.delete(0, tk.END)
    load_students()


# ================= BUTTONS =================

button_frame = tk.Frame(
    root,
    bg="#EAF2F8",
    height=85
)

button_frame.grid(
    row=5,
    column=0,
    sticky="ew",
    padx=15,
    pady=8
)

button_frame.grid_propagate(False)

for i in range(6):
    button_frame.grid_columnconfigure(i, weight=1)

button_settings = {
    "font": ("Arial", 10, "bold"),
    "fg": "white",
    "width": 15,
    "height": 2,
    "relief": "flat",
    "cursor": "hand2"
}

# Add Button
tk.Button(
    button_frame,
    text="ADD STUDENT",
    command=add_student,
    bg="#173B65",
    **button_settings
).grid(row=0, column=0, padx=4, pady=15, sticky="ew")

# Update Button
tk.Button(
    button_frame,
    text="UPDATE STUDENT",
    command=update_student,
    bg="#2874A6",
    **button_settings
).grid(row=0, column=1, padx=4, pady=15, sticky="ew")

# Delete Button
tk.Button(
    button_frame,
    text="DELETE STUDENT",
    command=delete_student,
    bg="#C0392B",
    **button_settings
).grid(row=0, column=2, padx=4, pady=15, sticky="ew")

# Search Button
tk.Button(
    button_frame,
    text="SEARCH STUDENT",
    command=search_student,
    bg="#148F77",
    **button_settings
).grid(row=0, column=3, padx=4, pady=15, sticky="ew")

# Clear Button
tk.Button(
    button_frame,
    text="CLEAR",
    command=clear_fields,
    bg="#7F8C8D",
    **button_settings
).grid(row=0, column=4, padx=4, pady=15, sticky="ew")

# Show All Button
tk.Button(
    button_frame,
    text="SHOW ALL",
    command=show_all_students,
    bg="#6C3483",
    **button_settings
).grid(row=0, column=5, padx=4, pady=15, sticky="ew")


# ================= FOOTER =================

footer = tk.Label(
    root,
    text="Student Management System | Python + SQLite",
    font=("Arial", 9),
    bg="#EAF2F8",
    fg="#52677D"
)

footer.grid(row=6, column=0, pady=5)


# ================= START APPLICATION =================

load_students()


def close_application():
    conn.close()
    root.destroy()


root.protocol("WM_DELETE_WINDOW", close_application)

root.mainloop()
