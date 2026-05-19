import json
import tempfile
import os
from tasklist.store import load, save

def test_load_returns_empty_dict_when_file_missing():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.chdir(tmpdir)
        store = load()
        assert store == {}

def test_load_reads_existing_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.chdir(tmpdir)
        test_store = {"tasks": [{"id": 1, "title": "test", "done": False}]}
        with open("tasks.json", "w") as f:
            json.dump(test_store, f)
        store = load()
        assert store == test_store

def test_save_writes_file():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.chdir(tmpdir)
        test_store = {"tasks": [{"id": 1, "title": "test", "done": False}]}
        save(test_store)
        with open("tasks.json", "r") as f:
            stored = json.load(f)
        assert stored == test_store

def test_save_indents_json():
    with tempfile.TemporaryDirectory() as tmpdir:
        os.chdir(tmpdir)
        test_store = {"tasks": []}
        save(test_store)
        with open("tasks.json", "r") as f:
            content = f.read()
        assert "  " in content  # check for indentation
