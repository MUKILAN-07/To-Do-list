#!/usr/bin/env python3
"""
Simple To-Do List CLI
Stores tasks in a local JSON file so they persist between runs.
"""

import json
import os
import sys
from datetime import datetime

DATA_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


def load_tasks():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r") as f:
        try:
            return json.load(f)
        except json.JSONDecodeError:
            return []


def save_tasks(tasks):
    with open(DATA_FILE, "w") as f:
        json.dump(tasks, f, indent=2)


def add_task(tasks, description):
    task = {
        "id": (max([t["id"] for t in tasks], default=0) + 1),
        "description": description,
        "done": False,
        "created": datetime.now().strftime("%Y-%m-%d %H:%M"),
    }
    tasks.append(task)
    save_tasks(tasks)
    print(f"Added task #{task['id']}: {description}")


def list_tasks(tasks, show_all=True):
    if not tasks:
        print("No tasks yet. Add one with: todo add \"buy milk\"")
        return
    for t in tasks:
        status = "x" if t["done"] else " "
        print(f"[{status}] #{t['id']} {t['description']}  (added {t['created']})")


def complete_task(tasks, task_id):
    for t in tasks:
        if t["id"] == task_id:
            t["done"] = True
            save_tasks(tasks)
            print(f"Marked #{task_id} as done.")
            return
    print(f"No task with id {task_id}")


def delete_task(tasks, task_id):
    new_tasks = [t for t in tasks if t["id"] != task_id]
    if len(new_tasks) == len(tasks):
        print(f"No task with id {task_id}")
        return
    save_tasks(new_tasks)
    print(f"Deleted #{task_id}")


def print_help():
    print("""To-Do CLI

Usage:
  python todo.py add "task description"
  python todo.py list
  python todo.py done <id>
  python todo.py delete <id>
  python todo.py help
""")


def main():
    args = sys.argv[1:]
    tasks = load_tasks()

    if not args or args[0] in ("help", "-h", "--help"):
        print_help()
        return

    command = args[0]

    if command == "add":
        if len(args) < 2:
            print("Please provide a task description.")
            return
        add_task(tasks, " ".join(args[1:]))

    elif command == "list":
        list_tasks(tasks)

    elif command == "done":
        if len(args) < 2 or not args[1].isdigit():
            print("Usage: todo.py done <id>")
            return
        complete_task(tasks, int(args[1]))

    elif command == "delete":
        if len(args) < 2 or not args[1].isdigit():
            print("Usage: todo.py delete <id>")
            return
        delete_task(tasks, int(args[1]))

    else:
        print(f"Unknown command: {command}")
        print_help()


if __name__ == "__main__":
    main()
