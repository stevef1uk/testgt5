import json
import os
import tempfile
import pytest
from tasklist.store import load, save


def test_load_empty():
    with tempfile.NamedTemporaryFile() as tmpfile:
        assert load(tmpfile.name) == {}


def test_load_save_roundtrip():
    with tempfile.NamedTemporaryFile() as tmpfile:
        original = {1: {"title": "Buy milk", "done": False}}
        save(original, tmpfile.name)
        loaded = load(tmpfile.name)
        assert loaded == original


def test_load_save_roundtrip_empty():
    with tempfile.NamedTemporaryFile() as tmpfile:
        original = {}
        save(original, tmpfile.name)
        loaded = load(tmpfile.name)
        assert loaded == original
