from typing import Dict, List, Tuple

def add_task(store: Dict, title: str) -> Dict:
    if not title:
        raise ValueError("Title cannot be blank")
    task_id = max(store.keys(), default=0) + 1
    store[task_id] = {"title": title, "done": False}
    return store

def list_tasks(store: Dict) -> List[Tuple]:
    return [(task_id, task) for task_id, task in store.items()]

def complete_task(store: Dict, task_id: int) -> Dict:
    if task_id not in store:
        raise ValueError(f"Task {task_id} not found")
    store[task_id]["done"] = True
    return store

def delete_task(store: Dict, task_id: int) -> Dict:
    if task_id not in store:
        raise ValueError(f"Task {task_id} not found")
    del store[task_id]
    return store
