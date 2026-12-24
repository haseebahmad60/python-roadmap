# Python Roadmap: Week 3 - CLI To-Do Manager Reference Guide

A comprehensive summary of the core Python concepts, design patterns, and best practices learned throughout building the CLI To-Do Manager.

---

## 📂 1. Directory Structure & Responsibilities
A professional Python application separates concerns instead of putting all code in a single file:
* **`main.py`**: CLI routing and command-line parsing (`argparse`). Does not contain business logic or storage details.
* **`todo.py`**: Business logic (adding, completing, filtering, and validating tasks).
* **`storage.py`**: Reads and writes data to the disk (JSON serialization).
* **`config.py`**: Global constants (e.g., database file paths).

---

## ⚠️ 2. Safe Dictionary Access: Brackets vs `.get()`
One of the most common causes of crashes in Python is accessing dictionary keys that might not exist.

### Direct Access: `task['priority']`
* **Use when:** You are 100% sure the key is present (e.g., `'completed'`, which is set by default on every task).
* **Behavior:** If the key is missing, Python raises a `KeyError` and halts.

### Safe Access: `task.get('priority')`
* **Use when:** The key is optional or might be missing (e.g., `"priority"`, which was only introduced on Day 5).
* **Behavior:** If the key is missing, it safely returns `None` (or a fallback value you define like `task.get('priority', 'normal')`) instead of crashing.

---

## 🛠️ 3. Handling Custom Exceptions & Validation
Instead of handling indexing logic directly in every action, centralize validation to keep code DRY (Don't Repeat Yourself).

### custom exceptions
Inheriting from the base `Exception` class creates clear, readable custom error types:
```python
class TaskNotFound(Exception):
    pass
```

### validation helper
We created a single helper to validate user-input task numbers:
```python
def validate_task_number(task_number, tasks):
    if task_number <= 0:
        raise TaskNotFound("Task number must be greater than zero.")
    if task_number > len(tasks):
        raise TaskNotFound(f"Task #{task_number} does not exist.")
    return task_number - 1
```

---

## ⚙️ 4. Functional Python: `lambda`, `map()`, and `filter()`

### `lambda` (Anonymous Functions)
Used for short, single-expression functions without a formal definition:
```python
# Instead of: def is_completed(t): return t["completed"]
# Use:
lambda t: t["completed"]
```

### `filter()`
Keeps only the items in a collection that satisfy a condition:
```python
# Filters out uncompleted tasks
completed_tasks = list(filter(lambda t: t["completed"] == True, tasks))
```

### `map()`
Applies the same operation to every item in a collection:
```python
# Converts all task titles to uppercase
uppercase_titles = list(map(lambda t: t["title"].upper(), tasks))
```

---

## 📦 5. Flexible Functions: `*args` and `**kwargs`

### `*args` (Positional Arguments)
Collects multiple extra positional arguments into a single **tuple**:
```python
def display_messages(*messages):
    for msg in messages:
        print(msg)

# Usage:
display_messages("Task added!", "Saved successfully.", "Done.")
```

### `**kwargs` (Keyword Arguments)
Collects multiple named arguments into a **dictionary**. Perfect for factory functions that build objects with optional parameters:
```python
def create_task(title, description, **kwargs):
    task = {
        "title": title,
        "description": description,
        "completed": False,
        **kwargs  # Merges optional arguments (like priority="high")
    }
    return task
```

---

## 🧪 6. Key Commands Reference
```bash
# Add a task with description and priority
python main.py -a "Learn Python" --description "Day 5 concepts" --priority high

# List all tasks
python main.py -l

# List completed or pending tasks
python main.py -l completed
python main.py -l pending

# Complete a task
python main.py --complete 1

# Remove a task
python main.py -r 1
```
