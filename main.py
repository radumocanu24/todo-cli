import json
import os
from datetime import datetime

DATA_FILE = "todos.json"


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    try:
        with open(DATA_FILE, "r", encoding="utf-8") as f:
            return json.load(f)
    except json.JSONDecodeError:
        # If the file is corrupted or empty, start fresh
        return []


def save_tasks(tasks):
    with open(DATA_FILE, "w", encoding="utf-8") as f:
        json.dump(tasks, f, indent=2, ensure_ascii=False)


def next_id(tasks):
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1


def list_tasks(tasks, show="all"):
    """
    show = "all" | "todo" | "done"
    """
    if show == "todo":
        filtered = [t for t in tasks if not t.get("done", False)]
        title = "Not done tasks"
    elif show == "done":
        filtered = [t for t in tasks if t.get("done", False)]
        title = "Done tasks"
    else:
        filtered = tasks
        title = "All tasks"

    if not filtered:
        print(f"\nNo tasks to show ({title.lower()}).\n")
        return

    print(f"\n{title}:")
    for t in filtered:
        status = "✅" if t.get("done", False) else "⬜"
        created = t.get("created_at", "unknown")
        print(f'  {status} [{t["id"]}] {t["title"]} (created {created})')
    print()

    print("\nYour tasks:")
    for task in tasks:
        status = "✅" if task["done"] else "⬜"
        print(f'  {status} [{task["id"]}] {task["title"]} (created {task["created_at"]})')
    print()


def add_task(tasks):
    title = input("Task title: ").strip()
    if not title:
        print("Title can’t be empty.\n")
        return

    task = {
        "id": next_id(tasks),
        "title": title,
        "done": False,
        "created_at": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Added!\n")


def mark_done(tasks):
    try:
        task_id = int(input("Enter task id to mark done: ").strip())
    except ValueError:
        print("Please enter a number.\n")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = True
            save_tasks(tasks)
            print("Marked done!\n")
            return

    print("Task id not found.\n")


def mark_undone(tasks):
    try:
        task_id = int(input("Enter task id to mark NOT done: ").strip())
    except ValueError:
        print("Please enter a number.\n")
        return

    for task in tasks:
        if task["id"] == task_id:
            task["done"] = False
            save_tasks(tasks)
            print("Marked not done.\n")
            return

    print("Task id not found.\n")


def delete_task(tasks):
    try:
        task_id = int(input("Enter task id to delete: ").strip())
    except ValueError:
        print("Please enter a number.\n")
        return

    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print("Task id not found.\n")
        return

    save_tasks(new_tasks)
    tasks[:] = new_tasks  # update list in-place
    print("Deleted.\n")


def main():
    tasks = load_tasks()

    while True:
        print("==== TODO CLI ====")
        print("1) List tasks")
        print("2) Add task")
        print("3) Mark done")
        print("4) Mark not done")
        print("5) Delete task")
        print("6) Quit")

        choice = input("Choose (1-6): ").strip()

        if choice == "1":
            print("\nList filter:")
            print("a) All")
            print("b) Not done")
            print("c) Done")
            f = input("Choose (a/b/c): ").strip().lower()

            if f == "b":
                list_tasks(tasks, show="todo")
            elif f == "c":
                list_tasks(tasks, show="done")
            else:
                list_tasks(tasks, show="all")

        elif choice == "2":
            add_task(tasks)

        elif choice == "3":
            mark_done(tasks)

        elif choice == "4":
            mark_undone(tasks)

        elif choice == "5":
            delete_task(tasks)

        elif choice == "6":
            print("Bye!")
            break

        else:
            print("Invalid choice. Pick 1-6.\n")


if __name__ == "__main__":
    main()
