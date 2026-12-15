<div align="center">

# CLI To-Do List Task Manager

### Persistent Command-Line Task Management Utility Built with Python

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://www.python.org/)
[![Interface](https://img.shields.io/badge/Interface-CLI-4EAA25?style=for-the-badge)](https://github.com/asadsajjadcodes-maker/Todo_list_python_app)

</div>

---

## 📖 Overview

**CLI To-Do List Task Manager** is a lightweight, interactive command-line application built in Python for managing daily tasks with persistent local text-file storage (`tasks.txt`).

---

## ✨ Features

- **Add Tasks:** Append new tasks directly to persistent disk storage (`tasks.txt`).
- **View Numbered Task List:** Read and display all active tasks with 1-based indexing (`enumerate`).
- **Delete Tasks by Index:** Validate user-selected task numbers and update the stored task list in place.
- **Interactive Menu Loop:** Continuous CLI loop that rejects out-of-range menu choices (`1–4`).
- **Lowercase Storage:** Tasks are saved in lowercase.

> **Note:** `tasks.txt` is created by the first **Add a task**. Choosing **View** or **Delete** before any task exists, or typing a non-numeric choice, currently raises an error.

---

## 📂 Project Structure

```text
Todo_list_python_app/
├── main.py          # Interactive CLI task manager entry point
├── .gitattributes
├── .gitignore       # Excludes runtime tasks.txt data and Python caches
└── README.md
```

---

## 🚀 Getting Started

### 1. Clone the Repository

```bash
git clone https://github.com/asadsajjadcodes-maker/Todo_list_python_app.git
cd Todo_list_python_app
```

### 2. Run the Application

```bash
python main.py
```

### 3. CLI Menu Options

```text
Todo List App
1. Add a task
2. View tasks
3. Delete a task
4. Exit
```

---

## 👤 Author

**Asad Sajjad**
- GitHub: [@asadsajjadcodes-maker](https://github.com/asadsajjadcodes-maker)
