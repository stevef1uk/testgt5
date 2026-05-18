# Task List CLI – Python Spec

## What you're building

A command-line task manager. The user can add tasks, list them, mark them done, and delete them. Tasks persist between runs in a local JSON file.

## Run it

```bash
cd tasklist
pip install -r requirements.txt
python -m tasklist add "Buy milk"
python -m tasklist list
python -m tasklist done 1
python -m tasklist delete 1
```

## File layout

```
tasklist/
├── requirements.txt
├── tasklist/
│   ├── __init__.py
│   ├── __main__.py      # CLI entry point
│   ├── store.py         # Load/save tasks to JSON
│   └── tasks.py         # Task logic
└── tests/
    ├── test_store.py
    └── test_tasks.py
```

## requirements.txt

```
pytest
```

No third-party libraries required for the main program. Only pytest for tests.

## Data model

A task is a plain Python dict stored in a JSON file (`tasks.json` in the current directory):

```json
{
  "next_id": 3,
  "tasks": [
    {"id": 1, "title": "Buy milk", "done": false},
    {"id": 2, "title": "Walk dog", "done": true}
  ]
}
```

## Modules

### tasklist/store.py

Handles reading and writing `tasks.json`.

```python
def load(path: str = "tasks.json") -> dict:
    """Return the full store dict. If file doesn't exist, return a fresh empty store."""

def save(store: dict, path: str = "tasks.json") -> None:
    """Write the store dict to the JSON file."""
```

- If the file does not exist, `load()` returns `{"next_id": 1, "tasks": []}` — do not raise an error.
- Always write with `indent=2` for readability.

### tasklist/tasks.py

Pure logic — no file I/O, no `print()`. All functions take and return plain dicts/lists.

```python
def add_task(store: dict, title: str) -> dict:
    """Add a new task. Return the updated store."""

def list_tasks(store: dict) -> list:
    """Return the list of all tasks."""

def complete_task(store: dict, task_id: int) -> dict:
    """Mark a task done. Raise ValueError if id not found."""

def delete_task(store: dict, task_id: int) -> dict:
    """Remove a task. Raise ValueError if id not found."""
```

Validation rules:
- `title` must be a non-empty string (strip whitespace; raise `ValueError` if blank)
- `task_id` must match an existing task (raise `ValueError` with a clear message if not)

### tasklist/\_\_main\_\_.py

CLI entry point. Parse `sys.argv` manually — no argparse required, but argparse is allowed.

Commands:

| Command | Behaviour |
|---------|-----------|
| `add <title>` | Add a task; print `Added: <title> (id=N)` |
| `list` | Print all tasks; print `No tasks.` if empty |
| `done <id>` | Mark task done; print `Done: <title>` |
| `delete <id>` | Delete task; print `Deleted: <title>` |

Output format for `list`:

```
1. [ ] Buy milk
2. [x] Walk dog
```

On error (bad id, blank title, unknown command): print a short error message to stderr and exit with code 1.

Load the store at the start of each run, perform the action, save the store, print the result.

## Tests

### tests/test_store.py

- `load()` on a missing file returns a fresh store (no exception)
- `save()` then `load()` round-trips correctly
- Store written with `indent=2`

### tests/test_tasks.py

- `add_task` increases the task count and assigns a unique id
- `add_task` with a blank title raises `ValueError`
- `list_tasks` returns all tasks
- `complete_task` sets `done` to `True`
- `complete_task` with unknown id raises `ValueError`
- `delete_task` removes the task from the list
- `delete_task` with unknown id raises `ValueError`
- Adding two tasks gives them different ids

## Run tests

```bash
cd tasklist
pytest -v
```

All tests must pass. No test may write to the real `tasks.json` — use `tmp_path` (pytest fixture) or a temp file for any file I/O tests.

## Definition of done

1. `pytest -v` passes with no errors
2. `python -m tasklist add "Hello"` creates a task and prints confirmation
3. `python -m tasklist list` shows it
4. `python -m tasklist done 1` marks it complete
5. `python -m tasklist delete 1` removes it
6. Running the program twice in a row preserves data between runs
