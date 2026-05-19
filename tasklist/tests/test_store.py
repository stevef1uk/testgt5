import pytest
from tasklist.store import TaskStore

def test_task_store():
    store = TaskStore()
    assert len(store.tasks) == 0

    store.add("task1")
    assert len(store.tasks) == 1
    assert store.tasks[0] == "task1"

    store.add("task2")
    assert len(store.tasks) == 2
    assert store.tasks[1] == "task2"

    store.remove("task1")
    assert len(store.tasks) == 1
    assert store.tasks[0] == "task2"
