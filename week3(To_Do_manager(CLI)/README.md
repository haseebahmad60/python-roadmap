# CLI To-Do Manager

A professional Python Command Line Interface (CLI) application to manage your tasks. This project was built to demonstrate best practices in modern Python development, including clean module structure, robust error handling, standard library CLI parsing, functional programming concepts, and data persistence using JSON.

---

## 🚀 Features

- **CLI-Based Task Management**: Add, complete, remove, and filter tasks using standard CLI flags.
- **Robust Validation**: Graceful input parsing that prevents invalid tasks, out-of-bounds inputs, and bad task numbers.
- **Custom Exceptions**: Implements professional error control paths (`TaskNotFound`) without exposing tracebacks to end users.
- **JSON Data Persistence**: Automatic, clean loading/saving of tasks data with indentation.
- **Task Filtering**: Filter your list to view all tasks, only completed tasks, or only pending tasks.
- **Extensible Architecture**: Structured cleanly across separate concerns: entry point/parsing (`main.py`), business logic (`todo.py`), storage utilities (`storage.py`), and constants (`config.py`).

---

## 🛠️ Requirements

- **Python Version**: Python 3.8 or higher.
- **External Packages**: None! This project runs entirely on the Python Standard Library.

---

## 📂 Project Structure

```text
python-roadmap/
└── week3-cli-todo/
    ├── main.py          # Command handling, argument parsing, & exception handling
    ├── todo.py          # Core business logic (add, list, remove, complete, validation)
    ├── storage.py       # JSON load/save operations
    ├── config.py        # Centralized configurations and constants
    ├── tasks.json       # JSON file containing tasks data
    ├── requirements.txt # Project compatibility description
    └── README.md        # Documentation
```

---

## 💻 How to Run

Below are common commands to manage your tasks.

### 1. Add a Task
Add tasks with an optional description or priority strength:
```bash
python main.py --add "Learn Python" --description "Practice functional programming"
python main.py -a "Practice Git" --priority high
```

### 2. List Tasks
View all tasks, or filter them:
```bash
# List all tasks
python main.py --list
# List only completed tasks
python main.py -l completed
# List only pending tasks
python main.py -l pending
```

### 3. Complete a Task
Mark a task as done using its list number:
```bash
python main.py --complete 1
```

### 4. Remove a Task
Delete a task from the list:
```bash
python main.py --remove 2
# or using short flag
python main.py -r 2
```

---

## 🧠 What We Practiced & Learned

During Week 3 of the Python Roadmap, we covered several core programming design patterns:
1. **Argparse Library**: Parsing complex arguments, adding flags (`--add`, `-l`), and validating choices.
2. **Separation of Concerns**: Decoupling CLI presentation logic (`main.py`), domain logic (`todo.py`), and IO persistence (`storage.py`).
3. **Data Serialization**: Writing and reading standard-compliant JSON payloads with proper fallback parsing.
4. **Functional Programming**:
   - `lambda`: Anonymous inline utility functions.
   - `map()`: Transforming lists of data dynamically.
   - `filter()`: Subsetting elements based on boolean functions.
5. **Collection Helpers**: `enumerate()` for generating 1-based lists and `zip()` for parallel sequences.
6. **Error & Exception Handling**:
   - Creating custom Exceptions (`TaskNotFound` inheriting from `Exception`).
   - Using `try...except...finally` blocks to isolate inputs and present clean user warnings instead of ugly system stack traces.
7. **Dynamic Parameter Passing**:
   - `*args` to collect arbitrary positional parameters into a tuple.
   - `**kwargs` to accept key-value pairs into a dictionary for task customization.
