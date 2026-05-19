import pytest
from tasklist.tasks import add_task, list_tasks, complete_task, delete_task

def test_add_task():
    store = {}
    new_store = add_task(store, "Buy milk")
    assert new_store == {1: {"title": "Buy milk", "done": False}}

def test_add_task_blank_title():
    store = {}
    with pytest.raises(ValueError):
        add_task(store, "")

def test_list_tasks():
    store = {1: {"title": "Buy milk", "done": False}, 2: {"title": "Read book", "done": True}}
    tasks_list = list_tasks(store)
    assert set(tasks_list) == {
        (1, {"title": "Buy milk", "done": False}),
        (2, {"title": "Read book", "done": True})
    }

def test_complete_task():
    store = {1: {"title": "Buy milk", "done": False}}
    new_store = complete_task(store, 1)
    assert new_store[1]["done"] == True

def test_complete_task_missing():
    store = {1: {"title": "Buy milk", "done": False}}
    with pytest.raises(ValueError):
        complete_task(store, 2)

def test_delete_task():
    store = {1: {"title": "Buy milk", "done": False}}
    new_store = delete_task(store, 1)
    assert new_store == {}

def test_delete_task_missing():
    store = {1: {"title": "Buy milk", "done": False}}
    with pytest.raises(ValueError):
        delete_task(store, 2)
