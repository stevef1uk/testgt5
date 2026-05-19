import sys
from.store import load, save
from.tasks import add_task, list_tasks, complete_task, delete_task

def main():
    store = load()
    if len(sys.argv) < 2:
        print("Usage: python -m tasklist [add|list|done|delete] [args]")
        sys.exit(1)

    command = sys.argv[1]

    try:
        if command == "add":
            if len(sys.argv) < 3:
                print("Usage: python -m tasklist add <title>")
                sys.exit(1)
            title = " ".join(sys.argv[2:])
            store = add_task(store, title)
            save(store)
            print(f"Task added: {title}")
        elif command == "list":
            tasks = list_tasks(store)
            if not tasks:
                print("No tasks.")
            for tid, task in tasks.items():
                status = "✓" if task["done"] else " "
                print(f"{tid}. [{status}] {task['title']}")
        elif command == "done":
            if len(sys.argv) < 3:
                print("Usage: python -m tasklist done <id>")
                sys.exit(1)
            task_id = int(sys.argv[2])
            store = complete_task(store, task_id)
            save(store)
            print(f"Task {task_id} marked done.")
        elif command == "delete":
            if len(sys.argv) < 3:
                print("Usage: python -m tasklist delete <id>")
                sys.exit(1)
            task_id = int(sys.argv[2])
            store = delete_task(store, task_id)
            save(store)
            print(f"Task {task_id} deleted.")
        else:
            print(f"Unknown command: {command}")
            sys.exit(1)
    except Exception as e:
        print(f"Error: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
