# Smart To-Do List Application

A simple and user-friendly desktop application built with **Python and Tkinter** to help users manage daily tasks, organize priorities, track completed activities and check current weather information in Berlin.

## 📌 Project Overview

The Smart To-Do List is a Python-based desktop application designed to improve daily productivity and task organization.

Users can create tasks, assign priority levels, edit existing tasks, mark tasks as completed and delete tasks when they are no longer needed. The application also integrates the Open-Meteo Weather API to display current temperature information for Berlin.

Task information is stored locally in a JSON file, allowing tasks to remain available when the application is restarted.

## ✨ Features

- **Add Tasks:** Create new tasks quickly and easily.
- **Priority Management:** Assign five different priority levels:
  - Very Low
  - Low
  - Medium
  - High
  - Very High
- **Edit Tasks:** Update existing task descriptions and priorities.
- **Complete Tasks:** Mark tasks as completed.
- **Delete Tasks:** Remove tasks from the task list.
- **Persistent Storage:** Automatically save and load tasks using JSON.
- **Weather Integration:** Retrieve current Berlin temperature using the Open-Meteo API.
- **Background Processing:** Run weather requests in a separate thread to keep the graphical interface responsive.
- **Error Handling:** Handle invalid inputs and weather service connection errors.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| Tkinter | Graphical User Interface (GUI) |
| JSON | Local task data storage |
| Requests | HTTP requests to external APIs |
| Threading | Background weather processing |
| Open-Meteo API | Current weather information |

## 📂 Project Structure

```text
Smart_ToDo_List/
│
├── api/
│   ├── __init__.py
│   └── weather_api.py
│
├── data/
│   └── tasks.json
│
├── gui/
│   ├── __init__.py
│   └── main_window.py
│
├── task/
│   ├── __init__.py
│   ├── task.py
│   ├── task_manager.py
│   └── task_parser.py
│
├── utils/
│   ├── __init__.py
│   └── file_handler.py
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

### Folder and File Description

| File / Folder | Description |
|---|---|
| `main.py` | Entry point of the application |
| `gui/` | Contains the graphical user interface |
| `gui/main_window.py` | Implements the main application window and task operations |
| `task/task.py` | Defines the Task class |
| `task/task_manager.py` | Contains task management methods |
| `task/task_parser.py` | Extracts time information using regular expressions |
| `api/weather_api.py` | Connects to the Open-Meteo Weather API |
| `utils/file_handler.py` | Handles JSON task loading and saving |
| `data/tasks.json` | Stores task information locally |
| `requirements.txt` | Lists external Python dependencies |
| `.gitignore` | Excludes unnecessary files from Git tracking |

## ⚙️ Installation and Setup

Follow these steps to run the application locally.

### 1. Clone the Repository

```bash
git clone https://github.com/YOUR-USERNAME/Smart_ToDo_List.git
```

### 2. Navigate to the Project Directory

```bash
cd Smart_ToDo_List
```

### 3. Create a Virtual Environment (Recommended)

```bash
python -m venv venv
```

Activate the virtual environment.

**Windows:**

```bash
venv\Scripts\activate
```

**macOS / Linux:**

```bash
source venv/bin/activate
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

The project uses the Python `requests` library for weather API integration.

**Note:** Tkinter is included with many standard Python installations. On some Linux distributions, it may need to be installed separately.

### 5. Run the Application

```bash
python main.py
```

The Smart To-Do List desktop application will open.

## 🚀 How to Use the Application

1. **Launch the application:** Run `python main.py`.
2. **Add a task:** Enter a task description in the input field.
3. **Select priority:** Choose a priority level from the dropdown menu.
4. **Add Task:** Click the Add Task button.
5. **Complete Task:** Select a task and click Complete Task.
6. **Edit Task:** Select a task and click Edit Task to update its description or priority.
7. **Delete Task:** Select a task and click Delete Task.
8. **Check Weather:** Click Check Weather to retrieve the current temperature in Berlin.

## 🌤️ Weather API Integration

The application uses the free Open-Meteo Weather API to retrieve current temperature information.

**API Provider:** [Open-Meteo](https://open-meteo.com/)

**API Endpoint:**

```text
https://api.open-meteo.com/v1/forecast
```

The application uses the following parameters:

- Latitude: `52.52`
- Longitude: `13.41`
- Current weather variable: `temperature_2m`

Weather requests are processed using Python threading to avoid blocking the graphical user interface.

No API key is required for this integration.

## 💾 Data Storage

The application uses JSON for local data persistence.

Tasks are stored in:

```text
data/tasks.json
```

Example JSON data:

```json
[
    {
        "title": "Complete project report",
        "priority": "High",
        "completed": false
    },
    {
        "title": "Study Python",
        "priority": "Medium",
        "completed": true
    }
]
```

The `file_handler.py` module provides two main functions:

- `load_tasks()` – Loads previously saved tasks.
- `save_tasks(tasks)` – Saves the updated task list.

## 🏗️ System Architecture
<img width="1920" height="1080" alt="System_Architecture" src="https://github.com/user-attachments/assets/81e608ed-8d64-4ecd-befb-859273d25e15" />

The application follows a modular, layered architecture:

1. **Presentation Layer:** Tkinter-based graphical user interface.
2. **Application Logic Layer:** Handles task operations and user interactions.
3. **Data Storage Layer:** Manages local JSON file storage.
4. **External API Layer:** Retrieves weather information from Open-Meteo.
5. **Utility Layer:** Provides reusable file-handling functionality.

This structure helps organize the project into separate modules and makes future development easier.

## 🔮 Future Improvements

Potential enhancements for future versions include:

- Add task deadlines and reminders.
- Implement automatic task scheduling.
- Add task categories and filtering.
- Introduce search functionality.
- Add calendar integration.
- Implement SQLite database storage.
- Add user authentication and multi-user support.
- Improve the graphical interface and responsiveness.
- Add support for multiple weather locations.

## 🤝 Contributing

Contributions, suggestions and improvements are welcome!

1. Fork the repository.
2. Create a new feature branch.
3. Commit your changes.
4. Push your branch.
5. Open a Pull Request.

## 📄 License

This project is available for educational and personal use. A formal open-source license can be added to the repository if you wish to permit reuse and redistribution.

## 👩‍💻 Author

**Manoj Kumar**

GitHub: [Your GitHub Profile](https://github.com/YOUR-USERNAME)

---

⭐ If you find this project useful, consider giving the repository a star!
