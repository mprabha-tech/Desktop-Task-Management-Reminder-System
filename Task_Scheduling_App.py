
import tkinter as tk
from tkinter import messagebox
import sqlite3
from datetime import datetime

# DATABASE
conn = sqlite3.connect("tasks.db")
cur = conn.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS tasks (
    task_id INTEGER PRIMARY KEY AUTOINCREMENT,
    task_name TEXT NOT NULL,
    status TEXT DEFAULT 'Pending'
)""")

columns = [c[1] for c in cur.execute("PRAGMA table_info(tasks)")]
for col in ("due_date", "due_time"):
    if col not in columns:
        cur.execute(f"ALTER TABLE tasks ADD COLUMN {col} TEXT")
conn.commit()

notified = set()
task_ids = []

# DISPLAY TASKS AND SEARCH
def view_tasks():
    task_list.delete(0, tk.END)
    task_ids.clear()
    keyword = search_entry.get().strip()

    cur.execute("""SELECT task_id, task_name, status, due_date, due_time
                   FROM tasks WHERE task_name LIKE ? ORDER BY task_id""",
                ('%' + keyword + '%',))

    for tid, name, status, date, time in cur.fetchall():
        task_ids.append(tid)
        task_list.insert(tk.END,
            f"{tid}. {name} - {status} | Due: {date or 'Not set'} {time or ''}")

# INPUT VALIDATION
def get_inputs():
    name, date, time = (e.get().strip() for e in (task_entry, date_entry, time_entry))

    if not name:
        messagebox.showwarning("Missing Task", "Please enter a task name.")
        return None

    if bool(date) != bool(time):
        messagebox.showwarning("Missing Schedule", "Please enter both the due date and time.")
        return None

    if date:
        try:
            datetime.strptime(date, "%Y-%m-%d")
            datetime.strptime(time, "%H:%M")
        except ValueError:
            messagebox.showerror("Invalid Schedule",
                "Use YYYY-MM-DD for the date and HH:MM for the time.")
            return None

    return name, date or None, time or None

def clear_inputs():
    for e in (task_entry, date_entry, time_entry):
        e.delete(0, tk.END)

def selected_id():
    selection = task_list.curselection()
    if not selection:
        messagebox.showwarning("No Selection", "Please select a task first.")
        return None
    return task_ids[selection[0]]

# ADD TASK
def add_task():
    data = get_inputs()
    if not data:
        return

    cur.execute("INSERT INTO tasks (task_name, due_date, due_time) VALUES (?, ?, ?)", data)
    conn.commit()
    clear_inputs()
    view_tasks()
    messagebox.showinfo("Task Added", f"'{data[0]}' has been added successfully.")

# EDIT TASK
def edit_task():
    tid = selected_id()
    if tid is None:
        return

    data = get_inputs()
    if not data:
        return

    cur.execute("""UPDATE tasks SET task_name=?, due_date=?, due_time=?,
                   status='Pending' WHERE task_id=?""", (*data, tid))
    conn.commit()
    notified.discard(tid)
    clear_inputs()
    view_tasks()
    messagebox.showinfo("Task Updated", f"'{data[0]}' has been updated successfully.")

# DELETE TASK
def delete_task():
    tid = selected_id()
    if tid is None:
        return

    if messagebox.askyesno("Confirm Deletion", "Are you sure you want to delete this task?"):
        cur.execute("SELECT task_name FROM tasks WHERE task_id=?", (tid,))
        name = cur.fetchone()[0]
        cur.execute("DELETE FROM tasks WHERE task_id=?", (tid,))
        conn.commit()
        notified.discard(tid)
        clear_inputs()
        view_tasks()
        messagebox.showinfo("Task Deleted", f"'{name}' has been deleted.")

# MARK COMPLETED
def complete_task():
    tid = selected_id()
    if tid is None:
        return

    cur.execute("UPDATE tasks SET status='Completed' WHERE task_id=?", (tid,))
    conn.commit()
    view_tasks()
    messagebox.showinfo("Task Completed", "The selected task has been marked as completed.")

# LOAD SELECTED TASK
def select_task(event):
    tid = selected_id()
    if tid is None:
        return

    cur.execute("SELECT task_name, due_date, due_time FROM tasks WHERE task_id=?", (tid,))
    record = cur.fetchone()

    if record:
        for entry, value in zip((task_entry, date_entry, time_entry), record):
            entry.delete(0, tk.END)
            entry.insert(0, value or "")

# AUTOMATIC POPUP REMINDERS
def check_reminders():
    now = datetime.now()
    cur.execute("""SELECT task_id, task_name, due_date, due_time
                   FROM tasks WHERE status='Pending'
                   AND due_date IS NOT NULL AND due_time IS NOT NULL""")

    for tid, name, date, time in cur.fetchall():
        if tid not in notified:
            try:
                deadline = datetime.strptime(date + " " + time, "%Y-%m-%d %H:%M")
                if now >= deadline:
                    notified.add(tid)
                    messagebox.showinfo("Deadline Reached",
                        f"Your task deadline has been reached!\n\nTask: {name}")
            except ValueError:
                continue

    root.after(30000, check_reminders)

# MAIN WINDOW
root = tk.Tk()
root.title("Task Scheduling and Reminder Application")
root.geometry("850x720")
root.configure(bg="#F2F4F7")

def label(text, size=12, bold=False):
    tk.Label(root, text=text, font=("Arial", size, "bold" if bold else "normal"),
             bg="#F2F4F7").pack(pady=5)

label("Task Scheduling Application", 22, True)
label("Organize and manage your daily tasks easily!")

entries = []
for title, width in [("Task Name", 45), ("Due Date (YYYY-MM-DD)", 25),
                     ("Due Time (HH:MM)", 25)]:
    label(title, 12, True)
    e = tk.Entry(root, font=("Arial", 12), width=width)
    e.pack(pady=4)
    entries.append(e)

task_entry, date_entry, time_entry = entries

label("Search Tasks", 12, True)
search_entry = tk.Entry(root, font=("Arial", 12), width=40)
search_entry.pack(pady=5)
search_entry.bind("<KeyRelease>", lambda event: view_tasks())

label("Saved Tasks", 12, True)
task_list = tk.Listbox(root, width=95, height=12, font=("Arial", 10))
task_list.pack(pady=8)
task_list.bind("<<ListboxSelect>>", select_task)

buttons = [
    ("Add Task", add_task), ("View Tasks", view_tasks),
    ("Edit Task", edit_task), ("Delete Task", delete_task),
    ("Mark Completed", complete_task), ("Exit", root.destroy)
]

frame = tk.Frame(root, bg="#F2F4F7")
frame.pack(pady=10)

for i, (name, action) in enumerate(buttons):
    tk.Button(frame, text=name, width=17, command=action).grid(
        row=i // 3, column=i % 3, padx=5, pady=5)

view_tasks()
root.after(1000, check_reminders)

try:
    root.mainloop()
finally:
    conn.close()
