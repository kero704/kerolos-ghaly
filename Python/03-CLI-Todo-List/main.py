import json
from pathlib import Path

DATA_FILE = Path(__file__).with_name("tasks.json")

def load_tasks():
    if not DATA_FILE.exists():
        return []
    try:
        return json.loads(DATA_FILE.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        print("Could not read tasks file; starting with an empty list.")
        return []

def save_tasks(tasks):
    DATA_FILE.write_text(json.dumps(tasks, indent=2), encoding="utf-8")

def show_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for number, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{number}. [{status}] {task['text']}")

def main():
    tasks = load_tasks()
    while True:
        print("\n1. Show tasks  2. Add task  3. Complete task  4. Delete task  5. Exit")
        choice = input("Choose: ").strip()
        if choice == "1":
            show_tasks(tasks)
        elif choice == "2":
            text = input("Task description: ").strip()
            if text:
                tasks.append({"text": text, "done": False})
                save_tasks(tasks)
        elif choice == "3":
            show_tasks(tasks)
            try:
                number = int(input("Task number: "))
                tasks[number - 1]["done"] = True
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "4":
            show_tasks(tasks)
            try:
                number = int(input("Task number: "))
                tasks.pop(number - 1)
                save_tasks(tasks)
            except (ValueError, IndexError):
                print("Invalid task number.")
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Choose a number from 1 to 5.")

if __name__ == "__main__":
    main()
