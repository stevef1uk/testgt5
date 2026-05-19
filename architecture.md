# Architecture for testgt5

## Overview
The task list CLI is a command-line task manager written in Python. It allows users to add tasks, list them, mark them done, and delete them. Tasks persist between runs in a local JSON file. The program consists of several modules: `store.py` handles reading and writing `tasks.json`, `tasks.py` contains pure logic for task management, and `__main__.py` is the CLI entry point.

## Planned file layout
The file layout is as follows:
- `tasklist/`
  - `requirements.txt`
  - `tasklist/`
    - `__init__.py`
    - `__main__.py` (CLI entry point)
    - `store.py` (handles JSON I/O)
    - `tasks.py` (task logic)
  - `tests/`
    - `test_store.py`
    - `test_tasks.py`

## Integration and testing
The program uses the following commands:
- `add <title>`: Add a task and print confirmation
- `list`: Print all tasks
- `done <id>`: Mark a task done and print confirmation
- `delete <id>`: Delete a task and print confirmation
The `store.py` module handles reading and writing `tasks.json`. The `tasks.py` module contains functions for adding, listing, completing, and deleting tasks. The `__main__.py` module parses `sys.argv` and performs the corresponding action.

## Acceptance mapping
The architecture satisfies the SPEC goals as follows:
- The program uses a JSON file to store tasks, which persists between runs.
- The `store.py` module handles reading and writing `tasks.json`.
- The `tasks.py` module contains pure logic for task management.
- The `__main__.py` module is the CLI entry point and parses `sys.argv`.
- The program uses the following commands: `add`, `list`, `done`, and `delete`.
- The program prints confirmation messages for each action.
- The program raises `ValueError` for invalid input (e.g., blank title, unknown id).

## Delivery phases
Since the SPEC does not list multiple phases, we will deliver the entire project at once. The following paths will be implemented:
- `tasklist/requirements.txt`
- `tasklist/__init__.py`
- `tasklist/__main__.py`
- `tasklist/store.py`
- `tasklist/tasks.py`
- `tasklist/tests/test_store.py`
- `tasklist/tests/test_tasks.py`

## Data model
A task is a plain Python dict stored in a JSON file (`tasks.json` in the current directory):

{
  "next_id": 3,
  "tasks": [
    {"id": 1, "title": "Buy milk", "done": false},
    {"id": 2, "title": "Walk dog", "done": true}
  ]
}

The `store.py` module handles reading and writing this JSON file.

## Modules
### tasklist/store.py
This module handles reading and writing `tasks.json`. It contains two functions: `load()` and `save()`.
- `load(path: str = "tasks.json") -> dict`: Returns the full store dict. If the file does not exist, returns a fresh empty store.
- `save(store: dict, path: str = "tasks.json") -> None`: Writes the store dict to the JSON file.

### tasklist/tasks.py
This module contains pure logic for task management. It contains four functions: `add_task()`, `list_tasks()`, `complete_task()`, and `delete_task()`.
- `add_task(store: dict, title: str) -> dict`: Adds a new task and returns the updated store.
- `list_tasks(store: dict) -> list`: Returns the list of all tasks.
- `complete_task(store: dict, task_id: int) -> dict`: Marks a task done and returns the updated store.
- `delete_task(store: dict, task_id: int) -> dict`: Removes a task and returns the updated store.

### tasklist/__main__.py
This module is the CLI entry point. It parses `sys.argv` and performs the corresponding action.

## Tests
The program includes two test files: `test_store.py` and `test_tasks.py`.
- `test_store.py`: Tests the `load()` and `save()` functions in `store.py`.
- `test_tasks.py`: Tests the functions in `tasks.py`.

