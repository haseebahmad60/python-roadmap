import argparse
from todo import(
    add_task,
    list_tasks,
    remove_task,
    complete_task,
    TaskNotFound,
    list_completed_tasks,
    list_pending_tasks,
)
def get_arguments():
    parser=argparse.ArgumentParser(description="A simple CLI to manage your tasks.")
    parser.add_argument(
        "-a",
        "--add",
        type=str,
        help="Add a new task"
    )
    parser.add_argument(
        "-l",
        "--list",
        action="store_true",
        help="List all tasks"
    )
    parser.add_argument(
        "-r",
        "--remove",
        type=int,
        help="Delete a task"
    )
    parser.add_argument(
        "--complete",
        type=int,
        help="enter task number to complete"

    )
  
    parser.add_argument(
        "--description",
        type=str,
        default=None,
        help="Task description"
    )
    parser.add_argument(

        "filter",
        nargs="?",
        choices=["completed","pending"],
        help="filter to find completed or pending tasks"

    )
    parser.add_argument(
        "--priority",
        type=str,
        help="priority strength in string{low,medium ,high}"
    )
    return parser.parse_args()


if __name__=="__main__":
    args=get_arguments()
    try:
        if args.add:
            add_task(args.add,args.description,priority=args.priority)
        elif args.list:
            if args.filter=="completed":
                list_completed_tasks()
            elif args.filter=="pending":
                list_pending_tasks()
            else:
                list_tasks()
        elif args.remove:
            remove_task(args.remove)
        elif args.complete:
            complete_task(args.complete)
    except TaskNotFound as e:
        print(f"Error: {e}")
    except Exception as e:
        print(f"Error: {e}")
    finally:
        print("\n everything is done")
   