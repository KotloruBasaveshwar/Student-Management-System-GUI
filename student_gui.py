import tkinter as tk
from tkinter import ttk, messagebox
import json


# =========================
# WINDOW
# =========================

window = tk.Tk()
window.title("Student Management System")
window.geometry("1200x700")
window.minsize(1000, 600)
window.configure(bg="#EEF2F7")


# =========================
# COLORS
# =========================

BG_COLOR = "#EEF2F7"
CARD_COLOR = "#FFFFFF"
HEADER_COLOR = "#1E293B"
TEXT_COLOR = "#1F2937"
SECONDARY_TEXT = "#64748B"
ENTRY_BG = "#F8FAFC"
BORDER_COLOR = "#CBD5E1"
BUTTON_COLOR = "#2563EB"
SUCCESS_COLOR = "#16A34A"
DANGER_COLOR = "#DC2626"


# =========================
# DATA
# =========================

students = []


def save_students():
    with open("Student.json", "w") as file:
        json.dump(students, file, indent=4)


def load_students():
    global students

    try:
        with open("Student.json", "r") as file:
            students = json.load(file)

    except FileNotFoundError:
        students = []


# =========================
# HEADER
# =========================

header_frame = tk.Frame(
    window,
    bg=HEADER_COLOR,
    height=90
)

header_frame.pack(
    fill="x",
    padx=0,
    pady=0
)

header_frame.pack_propagate(False)


title = tk.Label(
    header_frame,
    text="STUDENT MANAGEMENT SYSTEM",
    font=("Arial", 24, "bold"),
    bg=HEADER_COLOR,
    fg="white"
)

title.pack(pady=(18, 2))


subtitle = tk.Label(
    header_frame,
    text="Manage student records efficiently",
    font=("Arial", 10),
    bg=HEADER_COLOR,
    fg="#CBD5E1"
)

subtitle.pack()


# =========================
# MAIN CONTAINER
# =========================

main_frame = tk.Frame(
    window,
    bg=BG_COLOR
)

main_frame.pack(
    fill="both",
    expand=True,
    padx=25,
    pady=20
)


# =========================
# STUDENT DETAILS CARD
# =========================

details_frame = tk.LabelFrame(
    main_frame,
    text="  STUDENT DETAILS  ",
    font=("Arial", 13, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR,
    bd=1,
    relief="solid",
    padx=20,
    pady=15
)

details_frame.pack(
    side="left",
    fill="y",
    padx=(0, 15)
)


# =========================
# LABEL FUNCTION
# =========================

def create_label(text, row):
    label = tk.Label(
        details_frame,
        text=text,
        font=("Arial", 10, "bold"),
        bg=CARD_COLOR,
        fg=TEXT_COLOR
    )

    label.grid(
        row=row,
        column=0,
        sticky="w",
        padx=5,
        pady=9
    )

    return label


# =========================
# INPUT FUNCTION
# =========================

def create_entry(row):
    entry = tk.Entry(
        details_frame,
        font=("Arial", 10),
        width=23,
        bg=ENTRY_BG,
        fg=TEXT_COLOR,
        relief="solid",
        bd=1
    )

    entry.grid(
        row=row,
        column=1,
        padx=5,
        pady=9
    )

    return entry


# =========================
# FORM FIELDS
# =========================

create_label("Roll No:", 0)
roll_entry = create_entry(0)


create_label("Name:", 1)
name_entry = create_entry(1)


create_label("Age:", 2)
age_entry = create_entry(2)


create_label("Gender:", 3)

gender_var = tk.StringVar()
gender_var.set("Select")

gender_menu = tk.OptionMenu(
    details_frame,
    gender_var,
    "Male",
    "Female",
    "Other"
)

gender_menu.config(
    font=("Arial", 10),
    width=18,
    bg=ENTRY_BG,
    fg=TEXT_COLOR,
    relief="solid",
    bd=1
)

gender_menu.grid(
    row=3,
    column=1,
    padx=5,
    pady=9
)


create_label("Email:", 4)
email_entry = create_entry(4)


create_label("Phone:", 5)
phone_entry = create_entry(5)


create_label("Course:", 6)

course_var = tk.StringVar()
course_var.set("Select")

course_menu = tk.OptionMenu(
    details_frame,
    course_var,
    "BSc MSCS",
    "BCA",
    "BSc Computer Science",
    "BTech",
    "MCA",
    "Other"
)

course_menu.config(
    font=("Arial", 10),
    width=18,
    bg=ENTRY_BG,
    fg=TEXT_COLOR,
    relief="solid",
    bd=1
)

course_menu.grid(
    row=6,
    column=1,
    padx=5,
    pady=9
)


# =========================
# STUDENT RECORDS CARD
# =========================

records_frame = tk.LabelFrame(
    main_frame,
    text="  STUDENT RECORDS  ",
    font=("Arial", 13, "bold"),
    bg=CARD_COLOR,
    fg=TEXT_COLOR,
    bd=1,
    relief="solid",
    padx=15,
    pady=12
)

records_frame.pack(
    side="right",
    fill="both",
    expand=True
)
# ================= SEARCH SECTION =================

search_frame = tk.Frame(records_frame)
search_frame.pack(fill="x", pady=10)

search_label = tk.Label(
    search_frame,
    text="Search By:",
    font=("Arial", 11, "bold")
)
search_label.pack(side="left", padx=5)

search_var = tk.StringVar()
search_var.set("Name")

search_menu = ttk.Combobox(
    search_frame,
    textvariable=search_var,
    values=["Name", "Roll No"],
    state="readonly",
    width=12
)
search_menu.pack(side="left", padx=5)

search_entry = tk.Entry(
    search_frame,
    width=25
)
search_entry.pack(side="left", padx=5)

show_all_button = tk.Button(
    search_frame,
    text="Show All"
)
show_all_button.pack(side="left", padx=5)
search_entry.bind(
    "<Return>",
    lambda event: search_student()
)
# =========================
# TABLE
# =========================

columns = (
    "Roll No",
    "Name",
    "Age",
    "Gender",
    "Email",
    "Phone",
    "Course"
)


table_container = tk.Frame(
    records_frame,
    bg=CARD_COLOR
)

table_container.pack(
    fill="both",
    expand=True
)


student_table = ttk.Treeview(
    table_container,
    columns=columns,
    show="headings",
    selectmode="browse"
)


# =========================
# TABLE STYLE
# =========================

style = ttk.Style()

style.theme_use("clam")

style.configure(
    "Treeview",
    background="white",
    foreground=TEXT_COLOR,
    rowheight=32,
    fieldbackground="white",
    font=("Arial", 10)
)

style.configure(
    "Treeview.Heading",
    background=HEADER_COLOR,
    foreground="white",
    font=("Arial", 10, "bold"),
    padding=8
)

style.map(
    "Treeview",
    background=[("selected", "#DBEAFE")],
    foreground=[("selected", "#1E3A8A")]
)


# =========================
# TABLE COLUMNS
# =========================

column_widths = {
    "Roll No": 65,
    "Name": 115,
    "Age": 55,
    "Gender": 75,
    "Email": 150,
    "Phone": 105,
    "Course": 125
}



for column in columns:

    student_table.heading(
        column,
        text=column
    )

    student_table.column(
        column,
        width=column_widths[column],
        anchor="center"
    )


# =========================
# SCROLLBARS
# =========================

vertical_scrollbar = ttk.Scrollbar(
    table_container,
    orient="vertical",
    command=student_table.yview
)

horizontal_scrollbar = ttk.Scrollbar(
    table_container,
    orient="horizontal",
    command=student_table.xview
)


student_table.configure(
    yscrollcommand=vertical_scrollbar.set,
    xscrollcommand=horizontal_scrollbar.set
)


student_table.grid(
    row=0,
    column=0,
    sticky="nsew"
)

vertical_scrollbar.grid(
    row=0,
    column=1,
    sticky="ns"
)

horizontal_scrollbar.grid(
    row=1,
    column=0,
    sticky="ew"
)


table_container.grid_rowconfigure(
    0,
    weight=1
)

table_container.grid_columnconfigure(
    0,
    weight=1
)


# =========================
# CLEAR FORM
# =========================

def clear_form():

    roll_entry.delete(0, tk.END)
    name_entry.delete(0, tk.END)
    age_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)

    gender_var.set("Select")
    course_var.set("Select")


# =========================
# LOAD TABLE
# =========================

def load_table():

    for item in student_table.get_children():
        student_table.delete(item)

    for student in students:

        student_table.insert(
            "",
            "end",
            values=(
                student["Roll No"],
                student["Name"],
                student["Age"],
                student["Gender"],
                student["Email"],
                student["Phone"],
                student["Course"]
            )
        )


# =========================
# SEARCH
# =========================

def search_student():

    search_text = search_entry.get().strip().lower()

    # Clear current table
    for item in student_table.get_children():
        student_table.delete(item)

    # If search box is empty, show all students
    if search_text == "":
        load_table()
        return

    # Search students
    for student in students:

        if (
            search_text in student["Name"].lower()
            or search_text in student["Roll No"].lower()
            or search_text in student["Course"].lower()
        ):

            student_table.insert(
                "",
                "end",
                values=(
                    student["Roll No"],
                    student["Name"],
                    student["Age"],
                    student["Gender"],
                    student["Email"],
                    student["Phone"],
                    student["Course"]
                )
            )



# =========================
# ADD STUDENT
# =========================
def add_student():

    roll_no = roll_entry.get().strip()
    name = name_entry.get().strip()
    age = age_entry.get().strip()
    gender = gender_var.get()
    email = email_entry.get().strip()
    phone = phone_entry.get().strip()
    course = course_var.get()

    # Required fields
    if not roll_no or not name or not age or not email or not phone:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all student details."
        )
        return

    # Gender validation
    if gender == "Select":
        messagebox.showwarning(
            "Invalid Gender",
            "Please select a gender."
        )
        return

    # Course validation
    if course == "Select":
        messagebox.showwarning(
            "Invalid Course",
            "Please select a course."
        )
        return

    # Age validation
    if not age.isdigit() or not 15 <= int(age) <= 100:
        messagebox.showwarning(
            "Invalid Age",
            "Please enter a valid age."
        )
        return

    # Phone validation
    if not phone.isdigit() or len(phone) != 10:
        messagebox.showwarning(
            "Invalid Phone",
            "Phone number must contain exactly 10 digits."
        )
        return

    # Email validation
    if "@" not in email or "." not in email:
        messagebox.showwarning(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    # Duplicate Roll No
    for student in students:

        if student["Roll No"].lower() == roll_no.lower():

            messagebox.showwarning(
                "Duplicate Roll No",
                "This Roll No already exists."
            )
            return

    student = {
        "Roll No": roll_no,
        "Name": name,
        "Age": age,
        "Gender": gender,
        "Email": email,
        "Phone": phone,
        "Course": course
    }

    students.append(student)

    save_students()

    student_table.insert(
        "",
        "end",
        values=(
            roll_no,
            name,
            age,
            gender,
            email,
            phone,
            course
        )
    )

    clear_form()

    messagebox.showinfo(
        "Success",
        "Student added successfully!"
    )

# =========================
# DELETE STUDENT
# =========================

def delete_student():

    selected = student_table.selection()

    if not selected:

        messagebox.showwarning(
            "No Selection",
            "Please select a student to delete."
        )

        return

    confirm = messagebox.askyesno(
        "Delete Student",
        "Are you sure you want to delete this student?"
    )

    if not confirm:
        return

    selected_item = selected[0]

    values = student_table.item(
        selected_item,
        "values"
    )

    roll_no = values[0]

    for student in students:

        if student["Roll No"] == roll_no:

            students.remove(student)
            break

    save_students()

    student_table.delete(
        selected_item
    )

    clear_form()

    messagebox.showinfo(
        "Success",
        "Student deleted successfully!"
    )


# =========================
# SELECT STUDENT
# =========================

def select_student(event):

    selected = student_table.selection()

    if not selected:
        return

    values = student_table.item(
        selected[0],
        "values"
    )

    roll_entry.delete(0, tk.END)
    roll_entry.insert(0, values[0])

    name_entry.delete(0, tk.END)
    name_entry.insert(0, values[1])

    age_entry.delete(0, tk.END)
    age_entry.insert(0, values[2])

    gender_var.set(values[3])

    email_entry.delete(0, tk.END)
    email_entry.insert(0, values[4])

    phone_entry.delete(0, tk.END)
    phone_entry.insert(0, values[5])

    course_var.set(values[6])


student_table.bind(
    "<<TreeviewSelect>>",
    select_student
)


# =========================
# UPDATE STUDENT
# =========================
def update_student():

    selected = student_table.selection()

    if not selected:
        messagebox.showwarning(
            "No Selection",
            "Please select a student from the table."
        )
        return

    selected_item = selected[0]

    old_values = student_table.item(
        selected_item,
        "values"
    )

    old_roll_no = old_values[0]

    new_roll_no = roll_entry.get().strip()
    new_name = name_entry.get().strip()
    new_age = age_entry.get().strip()
    new_gender = gender_var.get()
    new_email = email_entry.get().strip()
    new_phone = phone_entry.get().strip()
    new_course = course_var.get()

    # Required fields
    if not new_roll_no or not new_name or not new_age:
        messagebox.showwarning(
            "Missing Information",
            "Please fill in all required details."
        )
        return

    # Age validation
    if not new_age.isdigit() or not 15 <= int(new_age) <= 100:
        messagebox.showwarning(
            "Invalid Age",
            "Please enter a valid age."
        )
        return

    # Phone validation
    if not new_phone.isdigit() or len(new_phone) != 10:
        messagebox.showwarning(
            "Invalid Phone",
            "Phone number must contain exactly 10 digits."
        )
        return

    # Email validation
    if "@" not in new_email or "." not in new_email:
        messagebox.showwarning(
            "Invalid Email",
            "Please enter a valid email address."
        )
        return

    # Gender
    if new_gender == "Select":
        messagebox.showwarning(
            "Invalid Gender",
            "Please select a gender."
        )
        return

    # Course
    if new_course == "Select":
        messagebox.showwarning(
            "Invalid Course",
            "Please select a course."
        )
        return

    # Duplicate Roll No check
    for student in students:

        if (
            student["Roll No"].lower() == new_roll_no.lower()
            and student["Roll No"] != old_roll_no
        ):

            messagebox.showwarning(
                "Duplicate Roll No",
                "This Roll No already exists."
            )
            return

    # Update student
    for student in students:

        if student["Roll No"] == old_roll_no:

            student["Roll No"] = new_roll_no
            student["Name"] = new_name
            student["Age"] = new_age
            student["Gender"] = new_gender
            student["Email"] = new_email
            student["Phone"] = new_phone
            student["Course"] = new_course

            break

    save_students()

    student_table.item(
        selected_item,
        values=(
            new_roll_no,
            new_name,
            new_age,
            new_gender,
            new_email,
            new_phone,
            new_course
        )
    )

    clear_form()

    messagebox.showinfo(
        "Success",
        "Student updated successfully!"
    )
# =========================
# BUTTON STYLE FUNCTION
# =========================

def create_button(
    parent,
    text,
    command,
    bg_color
):

    return tk.Button(
        parent,
        text=text,
        command=command,
        font=("Arial", 10, "bold"),
        bg=bg_color,
        fg="white",
        activebackground=bg_color,
        activeforeground="white",
        relief="flat",
        padx=12,
        pady=7,
        cursor="hand2"
    )


# =========================
# FORM BUTTONS
# =========================

button_frame = tk.Frame(
    details_frame,
    bg=CARD_COLOR
)

button_frame.grid(
    row=7,
    column=0,
    columnspan=2,
    pady=(15, 5)
)


add_button = create_button(
    button_frame,
    "Add Student",
    add_student,
    SUCCESS_COLOR
)

add_button.grid(
    row=0,
    column=0,
    padx=4
)


update_button = create_button(
    button_frame,
    "Update",
    update_student,
    BUTTON_COLOR
)

update_button.grid(
    row=0,
    column=1,
    padx=4
)


clear_button = create_button(
    button_frame,
    "Clear",
    clear_form,
    "#64748B"
)

clear_button.grid(
    row=1,
    column=0,
    columnspan=2,
    pady=8
)


# =========================
# RECORD BUTTONS
# =========================

search_button = create_button(
    search_frame,
    "Search",
    search_student,
    BUTTON_COLOR
)

search_button.pack(
    side="left",
    padx=5
)


show_all_button = create_button(
    search_frame,
    "Show All",
    load_table,
    "#64748B"
)

show_all_button.pack(
    side="left",
    padx=5
)


delete_button = create_button(
    search_frame,
    "Delete",
    delete_student,
    DANGER_COLOR
)

delete_button.pack(
    side="left",
    padx=5
)


# =========================
# ENTER KEY NAVIGATION
# =========================

def next_field(event):

    event.widget.tk_focusNext().focus()

    return "break"


roll_entry.bind(
    "<Return>",
    next_field
)

name_entry.bind(
    "<Return>",
    next_field
)

age_entry.bind(
    "<Return>",
    next_field
)

email_entry.bind(
    "<Return>",
    next_field
)

phone_entry.bind(
    "<Return>",
    next_field
)


# =========================
# START APPLICATION
# =========================

load_students()
load_table()

window.mainloop()