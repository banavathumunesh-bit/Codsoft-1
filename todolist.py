import tkinter as tk
from tkinter import messagebox

# Create the main window
root = tk.Tk()
root.title("To-Do List")
root.geometry("400x450")
root.resizable(False, False)

# Functions
def add_task():
    task = entry.get().strip()
    if task == "":
        messagebox.showwarning("Warning", "Please enter a task.")
        return
    listbox.insert(tk.END, task)
    entry.delete(0, tk.END)

def delete_task():
    selected = listbox.curselection()
    if not selected:
        messagebox.showwarning("Warning", "Please select a task.")
        return
    listbox.delete(selected)

def clear_tasks():
    if listbox.size() > 0:
        listbox.delete(0, tk.END)
    else:
        messagebox.showinfo("Info", "No tasks to clear.")

# Title
title = tk.Label(root, text="TO-DO LIST", font=("Arial", 18, "bold"))
title.pack(pady=10)

# Entry
entry = tk.Entry(root, width=30, font=("Arial", 14))
entry.pack(pady=10)

# Buttons
add_button = tk.Button(root, text="Add Task", width=15, command=add_task)
add_button.pack(pady=5)

delete_button = tk.Button(root, text="Delete Task", width=15, command=delete_task)
delete_button.pack(pady=5)

clear_button = tk.Button(root, text="Clear All", width=15, command=clear_tasks)
clear_button.pack(pady=5)

# Task List
listbox = tk.Listbox(root, width=40, height=12, font=("Arial", 12))
listbox.pack(pady=10)

# Run the application
root.mainloop()
