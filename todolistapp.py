import tkinter as tk
from tkinter import messagebox

# Add a new task
def add_task():
    task = entry.get()
    if task != "":
        task_listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task!")

# Delete the selected task
def delete_task():
    try:
        selected_index = task_listbox.curselection()[0]
        task_listbox.delete(selected_index)
    except:
        messagebox.showwarning("Warning", "Please select a task to delete!")

# Update the selected task
def update_task():
    try:
        selected_index = task_listbox.curselection()[0]
        updated_task = entry.get()
        if updated_task != "":
            task_listbox.delete(selected_index)
            task_listbox.insert(selected_index, updated_task)
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Please enter the updated task!")
    except:
        messagebox.showwarning("Warning", "Please select a task to update!")

# GUI Window
root = tk.Tk()
root.title("To-Do List App")
root.geometry("400x420")

# Heading
heading = tk.Label(root, text="My To-Do List", font=("Arial", 16))
heading.pack(pady=10)

# Entry Box
entry = tk.Entry(root, font=("Arial", 12), width=30)
entry.pack(pady=10)

# Button Frame
button_frame = tk.Frame(root)
button_frame.pack()

# Buttons: Add, Delete, Update
add_button = tk.Button(button_frame, text="Add Task", command=add_task, font=("Arial", 12))
add_button.grid(row=0, column=0, padx=5)

delete_button = tk.Button(button_frame, text="Delete Task", command=delete_task, font=("Arial", 12))
delete_button.grid(row=0, column=1, padx=5)

update_button = tk.Button(button_frame, text="Update Task", command=update_task, font=("Arial", 12))
update_button.grid(row=0, column=2, padx=5)

# Task List
task_listbox = tk.Listbox(root, font=("Arial", 12), width=40, height=10)
task_listbox.pack(pady=20)

# Run the app
root.mainloop()
