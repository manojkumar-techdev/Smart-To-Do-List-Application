
# imports modules for project
import tkinter as tk
from tkinter import messagebox, simpledialog, ttk

# used to run weather request in beckground
import threading

# collects information from weather API module
from api.weather_api import get_weather_status

from utils.file_handler import load_tasks, save_tasks


# creates SmartTodoApp class
class SmartTodoApp:

    def __init__(self, root):

        self.root = root
        self.root.title("A Smart To-Do List App")
        self.root.geometry("900x700")
        self.root.configure(bg="#f9f8f4")


        # stores task in an empty list
        self.tasks = load_tasks()


        # creates a tittle for To-Do application
        title = tk.Label(
            root,
            text="A Smart To-Do List App",
            font=("Arial", 30, "bold"),
            bg="#f4f6f9",
            fg="#BB1093"
        )
        title.pack(pady=14)


        # creates a welcome message
        welcome = tk.Label(
            root,
            text=" Manage Your Tasks and Organize Your Day ! ",
            font=("Arial", 15),
            bg="#e1edfe",
            fg="#1e3744"
        )
        welcome.pack()


        # creates a weather section
        weather_frame = tk.Frame(
            root,
            bg="#e3f2fd",
            padx=16,
            pady=10
        )
        weather_frame.pack(pady=10)


        # creates a weather heading
        weather_title = tk.Label(
            weather_frame,
            text="Berlin Weather",
            font=("Arial", 13, "bold"),
            bg="#e3f2fd",
            fg="#1565c0"
        )
        weather_title.pack()


        # dispalys weather result
        self.weather_label = tk.Label(
            weather_frame,
            text=" Click below to check current weather. ",
            font=("Arial", 12),
            bg="#FFF651",
            fg="#000000"
        )
        self.weather_label.pack(pady=7)


        # creates a button for weather checking
        self.weather_button = tk.Button(
            weather_frame,
            text=" Check Weather ! ",
            bg="#880A0A",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.check_weather_status
        )
        self.weather_button.pack(pady=5)


        # creates a section to take inputs
        input_frame = tk.Frame(root, bg="#f4f6f9")
        input_frame.pack(pady=18)

        self.task_entry = tk.Entry(
            input_frame,
            width=46,
            font=("Arial", 14)
        )
        self.task_entry.pack(side=tk.LEFT, padx=6)


        # creates a button for priority selection
        self.priority_var = tk.StringVar(value="Medium")

        self.priority_box = ttk.Combobox(
            input_frame,
            textvariable=self.priority_var,
            values=["Low", "Medium", "High"],
            state="readonly",
            width=12,
            font=("Arial", 12)
        )
        self.priority_box.pack(side=tk.LEFT, padx=6)


        # creates a CRUD button for -- Add
        tk.Button(
            input_frame,
            text=" Add Task ",
            bg="#0d68b2",
            fg="white",
            font=("Arial", 12),
            command=self.add_task
        ).pack(side=tk.LEFT, padx=6)



        # creates display area for all added tasks
        self.task_list = tk.Listbox(
            root,
            width=88,
            height=16,
            font=("Arial", 13),
            selectbackground="#90caf9"
        )
        self.task_list.pack(pady=14)

        # Display previously saved tasks
        self.refresh_tasks()


        # creates different buttons 
        button_frame = tk.Frame(root, bg="#f4f6f9")
        button_frame.pack(pady=10)


        # creates action button for "Completed" tasks
        tk.Button(
            button_frame,
            text="Complete Task",
            bg="#165318",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.complete_task
        ).pack(side=tk.LEFT, padx=8)


        # creates action button for "Edit" tasks
        tk.Button(
            button_frame,
            text="Edit Task",
            bg="#db8504",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.edit_task
        ).pack(side=tk.LEFT, padx=8)


        # creates action button for "Delete" tasks
        tk.Button(
            button_frame,
            text="Delete Task",
            bg="#ee1b0c",
            fg="white",
            font=("Arial", 12, "bold"),
            command=self.delete_task
        ).pack(side=tk.LEFT, padx=8)


    # updates the created tasks list
    def refresh_tasks(self):

        self.task_list.delete(0, tk.END)
        for task in self.tasks:

            status = "✓ " if task["completed"] else "○ "

            display = (
                f"{status} {task['title']} "
                f"| Priority: {task['priority']}"
            )
            self.task_list.insert(tk.END, display)


    # creates a function to add a new task to To-Do list
    def add_task(self):

        title = self.task_entry.get().strip()
        priority = self.priority_var.get()

        if not title:
            messagebox.showwarning(
                "Warning Message",
                "Please enter a valid task!"
            )
            return

        self.tasks.append({
            "title": title,
            "priority": priority,
            "completed": False
        })

        save_tasks(self.tasks)
        self.task_entry.delete(0, tk.END)
        self.refresh_tasks()

    # creates a function to mark a selected task as completed
    def complete_task(self):

        selected = self.task_list.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning Message",
                "Please select a valid task!"
            )
            return

        index = selected[0]

        self.tasks[index]["completed"] = True
        save_tasks(self.tasks)
        self.refresh_tasks()


    # creates a function to edit tasks in To-Do list
    def edit_task(self):

        selected = self.task_list.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning Message",
                "Please select a valid task!"
            )
            return

        index = selected[0]
        task = self.tasks[index]

        new_title = simpledialog.askstring(
            "Edit To Update Task",
            "Enter updated task:",
            initialvalue=task["title"],
            parent=self.root
        )

        if new_title is None:
            return

        new_title = new_title.strip()

        if not new_title:
            messagebox.showwarning(
                "Warning Message",
                "Empty task is not allowed !"
            )
            return


        # changing the priority of an existing task
        new_priority = simpledialog.askstring(
            "Edit Priority Message",
            "Enter priority (Low, Medium, High):",
            initialvalue=task["priority"],
            parent=self.root
        )

        if new_priority is None:
            return

        if new_priority.capitalize() not in ["Low", "Medium", "High"]:
            messagebox.showwarning(
                "Invalid Priority Selection",
                "Choose Low, Medium, High."
            )
            return

        task["title"] = new_title
        task["priority"] = new_priority.capitalize()

        save_tasks(self.tasks)
        self.refresh_tasks()


    # creates a funtion to delete a selected task from To-Do List
    def delete_task(self):

        selected = self.task_list.curselection()

        if not selected:
            messagebox.showwarning(
                "Warning Message",
                "Please select a valid task!"
            )
            return

        index = selected[0]

        del self.tasks[index]
        save_tasks(self.tasks)
        self.refresh_tasks()


    # creates a function to check weather information
    def check_weather_status(self):

        # shows a loading message
        self.weather_label.config(
            text="Loading weather information......!!!"
        )

        # disables button whe API request is running
        self.weather_button.config(
            state=tk.DISABLED
        )

        # runs an API request in background
        weather_thread = threading.Thread(
            target=self.fetch_weather_status,
            daemon=True
        )
        weather_thread.start()


    # creates a function to fetch weather from API
    def fetch_weather_status(self):

        weather_data = get_weather_status()

        # updates GUI
        self.root.after(
            0,
            self.update_weather_screen,
            weather_data
        )


    # creates a function to display weather result
    def update_weather_screen(self, weather_data):

        self.weather_label.config(
            text=weather_data
        )

        # enables button again
        self.weather_button.config(
            state=tk.NORMAL
        )
