import json
from pathlib import Path
from config import DEFAULT_FILE


def load_tasks(file=DEFAULT_FILE):
    """Loads tasks from the specified file. Returns an empty list if file doesn't exist or is invalid."""
    if not file.exists():
        return []
    try:
        with open(file,'r') as f:
            return json.load(f)
    except json.JSONDecodeError:
        return []

def save_tasks(tasks, file=DEFAULT_FILE):
    """Saves tasks to the specified JSON file."""
    with file.open('w') as f:
        json.dump(tasks, f, indent=4)

