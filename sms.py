from tkinter import *
from tkinter import ttk
from tkinter import messagebox

root = Tk()
root.geometry("900x600")
root.title("Student Management System")
root.configure(bg="lightblue")


# ---------------- FUNCTIONS ----------------

def add_student():
    roll = roll_entry.get()
    name = name_entry.get()
    student_class = class_entry.get()
    age = age_entry.get()
    phone = phone_entry.get()

    if roll == "" or name == "" or student_class == "" or age == "" or phone == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    # Check if roll number already exists
    for item in table.get_children():
        values = table.item(item)["values"]

        if values[0] == roll:
            messagebox.showerror("Error", "Roll number already exists")
            return

    table.insert(
        "",
        END,
        values=(roll, name, student_class, age, phone)
    )

    messagebox.showinfo("Success", "Student added successfully")

    clear_fields()


def delete_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a student")
        return

    for item in selected:
        table.delete(item)

    clear_fields()

    messagebox.showinfo("Success", "Student deleted successfully")


def select_student(event):
    selected = table.selection()

    if not selected:
        return

    item = table.item(selected[0])
    values = item["values"]

    roll_entry.delete(0, END)
    roll_entry.insert(0, values[0])

    name_entry.delete(0, END)
    name_entry.insert(0, values[1])

    class_entry.delete(0, END)
    class_entry.insert(0, values[2])

    age_entry.delete(0, END)
    age_entry.insert(0, values[3])

    phone_entry.delete(0, END)
    phone_entry.insert(0, values[4])


def update_student():
    selected = table.selection()

    if not selected:
        messagebox.showwarning("Warning", "Please select a student")
        return

    roll = roll_entry.get()
    name = name_entry.get()
    student_class = class_entry.get()
    age = age_entry.get()
    phone = phone_entry.get()

    if roll == "" or name == "" or student_class == "" or age == "" or phone == "":
        messagebox.showwarning("Warning", "Please fill all fields")
        return

    table.item(
        selected[0],
        values=(roll, name, student_class, age, phone)
    )

    messagebox.showinfo("Success", "Student information updated")

    clear_fields()


def clear_fields():
    roll_entry.delete(0, END)
    name_entry.delete(0, END)
    class_entry.delete(0, END)
    age_entry.delete(0, END)
    phone_entry.delete(0, END)


def search_student():
    search_value = search_entry.get().lower()

    if search_value == "":
        messagebox.showwarning("Warning", "Enter a roll number or name")
        return

    # Remove current selection
    for item in table.selection():
        table.selection_remove(item)

    found = False

    for item in table.get_children():
        values = table.item(item)["values"]

        roll = str(values[0]).lower()
        name = str(values[1]).lower()

        if search_value in roll or search_value in name:
            table.selection_set(item)
            table.focus(item)
            table.see(item)
            found = True

    if not found:
        messagebox.showinfo("Search", "Student not found")


# ---------------- TITLE ----------------

title = Label(
    root,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 25, "bold"),
    bg="darkblue",
    fg="white",
    pady=15
)

title.pack(fill=X)


# ---------------- INPUT FRAME ----------------

input_frame = Frame(root, bg="lightblue")
input_frame.pack(pady=20)


# Roll Number
Label(
    input_frame,
    text="Roll Number",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).grid(row=0, column=0, padx=10, pady=8)

roll_entry = Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

roll_entry.grid(row=0, column=1, padx=10)


# Name
Label(
    input_frame,
    text="Name",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).grid(row=1, column=0, padx=10, pady=8)

name_entry = Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

name_entry.grid(row=1, column=1, padx=10)


# Class
Label(
    input_frame,
    text="Class",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).grid(row=0, column=2, padx=10, pady=8)

class_entry = Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

class_entry.grid(row=0, column=3, padx=10)


# Age
Label(
    input_frame,
    text="Age",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).grid(row=1, column=2, padx=10, pady=8)

age_entry = Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

age_entry.grid(row=1, column=3, padx=10)


# Phone
Label(
    input_frame,
    text="Phone",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).grid(row=2, column=0, padx=10, pady=8)

phone_entry = Entry(
    input_frame,
    font=("Arial", 12),
    width=25
)

phone_entry.grid(row=2, column=1, padx=10)


# ---------------- BUTTON FRAME ----------------

button_frame = Frame(root, bg="lightblue")
button_frame.pack(pady=10)


add_button = Button(
    button_frame,
    text="Add Student",
    font=("Arial", 11, "bold"),
    bg="green",
    fg="white",
    width=15,
    command=add_student
)

add_button.grid(row=0, column=0, padx=5)


update_button = Button(
    button_frame,
    text="Update",
    font=("Arial", 11, "bold"),
    bg="orange",
    width=15,
    command=update_student
)

update_button.grid(row=0, column=1, padx=5)


delete_button = Button(
    button_frame,
    text="Delete",
    font=("Arial", 11, "bold"),
    bg="red",
    fg="white",
    width=15,
    command=delete_student
)

delete_button.grid(row=0, column=2, padx=5)


clear_button = Button(
    button_frame,
    text="Clear",
    font=("Arial", 11, "bold"),
    bg="gray",
    fg="white",
    width=15,
    command=clear_fields
)

clear_button.grid(row=0, column=3, padx=5)


# ---------------- SEARCH ----------------

search_frame = Frame(root, bg="lightblue")
search_frame.pack(pady=10)

Label(
    search_frame,
    text="Search:",
    font=("Arial", 12, "bold"),
    bg="lightblue"
).pack(side=LEFT, padx=5)

search_entry = Entry(
    search_frame,
    font=("Arial", 12),
    width=25
)

search_entry.pack(side=LEFT, padx=5)

search_button = Button(
    search_frame,
    text="Search",
    font=("Arial", 11, "bold"),
    command=search_student
)

search_button.pack(side=LEFT, padx=5)


# ---------------- TABLE ----------------

table_frame = Frame(root)
table_frame.pack(pady=10, fill=BOTH, expand=True)


columns = (
    "Roll Number",
    "Name",
    "Class",
    "Age",
    "Phone"
)

table = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings"
)


# Table headings
for column in columns:
    table.heading(column, text=column)
    table.column(column, width=150)


table.pack(
    side=LEFT,
    fill=BOTH,
    expand=True
)


# Scrollbar
scrollbar = Scrollbar(
    table_frame,
    orient=VERTICAL,
    command=table.yview
)

scrollbar.pack(side=RIGHT, fill=Y)

table.configure(yscrollcommand=scrollbar.set)


# Select student when clicked
table.bind(
    "<ButtonRelease-1>",
    select_student
)


# ---------------- START PROGRAM ----------------

root.mainloop()