import storage 

class TaskNotFound(Exception):
    """Exception raised when a requested task does not exist or index is out of bounds."""
    pass

def validate_task_number(task_number: int, tasks: list) -> int:
    """Validates the task number against the loaded tasks list.
    
    Raises:
        TaskNotFound: If the task number is out of bounds or invalid.
        
    Returns:
        int: The 0-based index of the task.
    """
    if task_number <= 0:
        raise TaskNotFound(f"Invalid task number: {task_number}. Task number must be greater than zero.")
    if task_number > len(tasks):
        raise TaskNotFound(f"Task number {task_number} does not exist. Total tasks available: {len(tasks)}.")
    return task_number - 1
        
def create_task(title: str, description: str = None, **kwargs) -> dict:
    """Creates a dictionary representing a task, supporting optional fields via kwargs."""
    task = {
        "title": title,
        "description": description or "",
        "completed": False,
        **kwargs
    }
    return task

def add_task(title: str, description: str = None, **kwargs) -> None:
    """Adds a new task to the task list and saves it to storage."""
    tasks = storage.load_tasks()
    task = create_task(title, description, **kwargs)
    tasks.append(task)
    storage.save_tasks(tasks)
    display_messages(f"Task '{title}' added successfully.", "Saved to tasks.json")

def list_tasks() -> None:
    """Lists all tasks currently in storage with status and priority details."""
    tasks = storage.load_tasks()
    if not tasks:
        display_messages("No tasks found.", "Use add command to add tasks...")
        return
    for number, task in enumerate(tasks, start=1):
        status = "[x]" if task.get('completed') else "[ ]"
        priority_str = f" [Priority: {task['priority']}]" if task.get('priority') else ""
        desc_str = f" - {task['description']}" if task.get('description') else ""
        print(f"{number}. {status} {task['title']}{desc_str}{priority_str}")

def remove_task(task_number: int) -> None:
    """Removes a task from storage by its 1-based index."""
    tasks = storage.load_tasks()
    index = validate_task_number(task_number, tasks)
    removed = tasks.pop(index)
    storage.save_tasks(tasks)
    display_messages(f"Task '{removed['title']}' removed successfully.")
    
def complete_task(task_number: int) -> None:
    """Marks a task as completed in storage."""
    tasks = storage.load_tasks()
    index = validate_task_number(task_number, tasks)
    
    if tasks[index]["completed"]:
        display_messages(f"Task '{tasks[index]['title']}' is already completed.")
        return
    
    tasks[index]["completed"] = True
    storage.save_tasks(tasks)
    display_messages(f"Task '{tasks[index]['title']}' completed successfully.")

def list_completed_tasks() -> None:
    """Filters and lists all completed tasks using lambda and filter."""
    tasks = storage.load_tasks()
    completed_tasks = list(filter(lambda task: task.get("completed") is True, tasks))
    if not completed_tasks:
        display_messages("No completed tasks found.")
        return
    display_messages("Completed Tasks:")
    for number, task in enumerate(completed_tasks, start=1):
        print(f"{number}. [x] {task['title']}")

def list_pending_tasks() -> None:
    """Filters and lists all pending tasks using lambda and filter."""
    tasks = storage.load_tasks()
    pending_tasks = list(filter(lambda task: task.get("completed") is False, tasks))
    if not pending_tasks:
        display_messages("No pending tasks found.")
        return
    display_messages("Pending Tasks:")
    for number, task in enumerate(pending_tasks, start=1):
        print(f"{number}. [ ] {task['title']}")

def capitalize_titles() -> list:
    """Demonstrates map() by returning all task titles capitalized."""
    tasks = storage.load_tasks()
    capitalized = list(map(lambda task: task["title"].upper(), tasks))
    return capitalized

def display_messages(*messages: str) -> None:
    """Prints variable positional arguments (demonstrating *args)."""
    for msg in messages:
        print(msg)


