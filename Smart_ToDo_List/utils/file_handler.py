import json
from pathlib import Path

# Find the project folder
PROJECT_FOLDER = Path(__file__).resolve().parent.parent

# Store tasks inside data/tasks.json
TASKS_FILE = PROJECT_FOLDER / "data" / "tasks.json"


# creates function to store tasks 
def save_tasks(tasks):
    try:
        TASKS_FILE.parent.mkdir(parents=True, exist_ok=True)

        with open(TASKS_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4)

    except OSError as error:
        print("Error in saving tasks:", error)


# creates function to load tasks back when app is reopned
def load_tasks():
    try:
        with open(TASKS_FILE, "r", encoding="utf-8") as file:
            return json.load(file)

    except FileNotFoundError:
        return []

    except (json.JSONDecodeError, OSError) as error:
        print("Error in loading tasks:", error)
        return []
