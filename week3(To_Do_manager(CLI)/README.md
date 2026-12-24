# CLI To-Do Manager

A command-line task manager that stores tasks in JSON. I built it to practice `argparse`, separating business logic from storage, custom exceptions, filtering, and optional task fields.

## Features

- Add a task with an optional description and priority
- List all, completed, or pending tasks
- Mark a task complete by its displayed number
- Remove a task by its displayed number
- Validate task numbers with a custom `TaskNotFound` exception
- Persist tasks in `tasks.json`

## Project structure

```text
|-- main.py          # Argument parsing and command routing
|-- todo.py          # Task creation, validation, and operations
|-- storage.py       # JSON loading and saving
|-- config.py        # Default data-file path
|-- tasks.json       # Local task data
|-- notes.md         # Concepts practiced
`-- Requirements.txt # Standard-library compatibility note
```

## Usage

Run commands from this directory:

```powershell
python main.py --add "Learn Python" --description "Review argparse" --priority high
python main.py --list
python main.py --list completed
python main.py --complete 1
python main.py --remove 1
```

No third-party packages are required.

## Concepts demonstrated

- Command-line flags and optional arguments
- JSON persistence
- Module boundaries for CLI, logic, configuration, and storage
- Custom exceptions and input validation
- `filter`, `map`, `lambda`, `*args`, and `**kwargs` as learning exercises

## Limitations

- Task numbers depend on the current list order and are not stable IDs.
- Priority values are accepted as text and are not restricted to a fixed set.
- The project has no automated tests, due dates, editing command, or concurrent access support.
