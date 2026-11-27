# To-Do List Manager

A simple menu-driven command-line task manager built with Python. Tasks are stored in a JSON file so they remain available after the application is closed.

## Features

- Add tasks
- View all tasks and their status
- Delete tasks by ID
- Mark tasks as completed
- Save and load tasks using JSON
- Basic input and file error handling

## Requirements

- Python 3.8 or newer
- No third-party packages required

## How to run

1. Extract the ZIP file.
2. Open a terminal in the `todo_list_manager` folder.
3. Run:

   ```bash
   python3 main.py
   ```

## Data storage

The application automatically creates `tasks.json` when the first task is saved. Do not delete this file if you want to keep your tasks.

## Project structure

```text
todo_list_manager/
├── main.py
├── tasks.json
└── README.md
```

## Concepts demonstrated

- Functions and separation of concerns
- Lists and dictionaries
- JSON file reading and writing
- Exception handling
- Menu-driven loops and conditional statements
