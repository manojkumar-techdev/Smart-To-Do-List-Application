# import TKinter library for Graphical User Interfaces (GUI)
import tkinter as tk

# import class from another python file
from gui.main_window import SmartTodoApp


def main():
    try:
        # Create the main Tkinter window
        root = tk.Tk()

        # Configure application window
        root.title("A Smart To-Do List App")
        root.geometry("800x600")
        root.resizable(True, True)

        # Create the application
        app = SmartTodoApp(root)

        # Start the GUI event loop
        root.mainloop()

    # Handles an exception
    except Exception as error:
        print(f"Application error: {error}")


if __name__ == "__main__":
    main()
