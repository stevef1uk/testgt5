import sys
from .store import load_store, save_store
from .tasks import add_task, list_tasks, complete_task, delete_task

def main() -> None:
    store = load_store()
    
    if len(sys.argv) <= 1:
        print("Usage: <add/list/done/delete> [args]")
        sys.exit(1)
        
    cmd = sys.argv[1]
    
    if cmd == "add":
        title = sys.argv[2]
        try:
            store = add_task(store, title)
            save_store(store)
        except ValueError as e:
            print(f"Error: {e}")
            
    elif cmd == "list":
        tasks = list_tasks(store)
        for id, task in tasks:
            done = "✔" if task["done"] else " "
            print(f"{done} {id}. {task['title']}")
            
    elif cmd == "done":
        id = int(sys.argv[2])
        try:
            store = complete_task(store, id)
            save_store(store)
        except ValueError as e:
            print(f"Error: {e}")
            
    elif cmd == "delete":
        id = int(sys.argv[2])
        try:
            store = delete_task(store, id)
            save_store(store)
        except ValueError as e:
            print(f"Error: {e}")
            
    else:
        print("Usage: <add/list/done/delete> [args]")
        sys.exit(1)

if __name__ == "__main__":
    main()
