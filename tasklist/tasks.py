from typing import Dict, List

def add_task(store: Dict[int, Dict[str, str]], title: str) -> Dict[int, Dict[str, str]]:
    if not title.strip():
        raise ValueError("Task title cannot be blank")
    new_id = max(store.keys(), default=0) + 1
    store[new_id] = {"title": title.strip(), "done": False}
    return store

def list_tasks(store: Dict[int, Dict[str, str]]) -> List[Dict[str, str]]:
    return [{"id": k, **v} for k, v in store.items()]

def complete_task(store: Dict[int, Dict[str, str]], task_id: int) -> Dict[int, Dict[str, str]]:
    if task_id not in store:
        raise ValueError(f"Task with ID {task_id} not found")
    store[task_id]["done"] = True
    return store

def delete_task(store: Dict[int, Dict[str, str]], task_id: int) -> Dict[int, Dict[str, str]]:
    if task_id not in store:
        raise ValueError(f"Task with ID {task_id} not found")
    del store[task_id]
    return store
