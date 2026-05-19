# Implementation Plan

The implementation plan will involve the following steps:
* Implement tasklist/requirements.txt per architecture (gt5-ynr)
* Implement tasklist/__init__.py per architecture (gt5-isv)
* Implement tasklist/__main__.py per architecture (gt5-d4o)
* Implement tasklist/store.py per architecture (gt5-xo0)
* Implement tasklist/tasks.py per architecture (gt5-a44)
* Implement tasklist/tests/test_store.py per architecture (gt5-0om)
* Implement tasklist/tests/test_tasks.py per architecture (gt5-b5c)

# Tasklist Implementation
The tasklist implementation will involve creating the following files:
* requirements.txt
* __init__.py
* __main__.py
* store.py
* tasks.py
* tests/test_store.py
* tests/test_tasks.py

Each file will be implemented according to the specifications provided in the architecture.md file.

# Testing
The testing will involve running the pytest tests to ensure that the implementation meets the requirements.

# Conclusion
The implementation plan will be completed once all the tasks are completed and the testing is successful.

## Data Model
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

