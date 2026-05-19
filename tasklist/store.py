import json
from typing import Dict

def load(path: str = "tasks.json") -> Dict:
    try:
        with open(path, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return {}

def save(store: Dict, path: str = "tasks.json") -> None:
    with open(path, "w") as f:
        json.dump(store, f, indent=2)
