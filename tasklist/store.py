import json
import os
from typing import Dict, Union

Store = Dict[Union[int, str], dict]


def _normalize_keys(store: dict) -> Store:
    out: Store = {}
    for key, value in store.items():
        if isinstance(key, str) and key.isdigit():
            key = int(key)
        out[key] = value
    return out


def load(path: str = "tasks.json") -> Store:
    if not os.path.exists(path):
        return {}
    with open(path, "r", encoding="utf-8") as f:
        raw = f.read()
    if not raw.strip():
        return {}
    data = json.loads(raw)
    if not isinstance(data, dict):
        return {}
    return _normalize_keys(data)


def save(store: Store, path: str = "tasks.json") -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(store, f, indent=2)
