from tasklist.tasks import add_task, list_tasks, complete_task, delete_task

def test_add_task():
    store = {}
    store = add_task(store, "Test task")
    assert "tasks" in store
    assert len(store["tasks"]) == 1
    task = store["tasks"][0]
    assert task["title"] == "Test task"
    assert task["done"] == False
    assert task["id"] == 1

def test_add_task_empty_title():
    store = {}
    try:
        add_task(store, "")
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_list_tasks():
    store = {"tasks": [{"id": 1, "title": "Test", "done": False}]}
    tasks = list_tasks(store)
    assert len(tasks) == 1
    assert tasks[0]["title"] == "Test"

def test_complete_task():
    store = {"tasks": [{"id": 1, "title": "Test", "done": False}]}
    store = complete_task(store, 1)
    assert store["tasks"][0]["done"] == True

def test_complete_task_not_found():
    store = {"tasks": []}
    try:
        complete_task(store, 1)
        assert False, "Expected ValueError"
    except ValueError:
        pass

def test_delete_task():
    store = {"tasks": [{"id": 1, "title": "Test", "done": False}, {"id": 2, "title": "Test2", "done": False}]}
    store = delete_task(store, 1)
    assert len(store["tasks"]) == 1
    assert store["tasks"][0]["id"] == 2

def test_delete_task_not_found():
    store = {"tasks": []}
    try:
        delete_task(store, 1)
        assert False, "Expected ValueError"
    except ValueError:
        pass
