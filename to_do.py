import os

TASKS_FILE = "tasks.txt"

def load_tasks():
    """Load tasks from file into a list of dictionaries"""
    tasks = []
    if os.path.exists(TASKS_FILE):
        with open(TASKS_FILE, "r") as f:
            for line in f:
                line = line.strip()
                if line:
                    description, status = line.split(" | ")
                    tasks.append({"task": description, "completed": status == "Completed"})
    return tasks

def save_tasks(tasks):
    """Save tasks to file"""
    with open(TASKS_FILE, "w") as f:
        for task in tasks:
            status = "Completed" if task["completed"] else "Pending"
            f.write(f"{task['task']} | {status}\n")

def add_task(tasks):
    task_desc = input("Enter new task: ").strip()
    if task_desc:
        tasks.append({"task": task_desc, "completed": False})
        save_tasks(tasks)
        print("✅ Task added successfully.")
    else:
        print("⚠️ Task description cannot be empty.")

def delete_task(tasks):
    display_tasks(tasks)
    try:
        choice = int(input("Enter task number to delete: ")) - 1
        if 0 <= choice < len(tasks):
            removed = tasks.pop(choice)
            save_tasks(tasks)
            print(f"🗑️ Task '{removed['task']}' deleted.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def mark_completed(tasks):
    display_tasks(tasks)
    try:
        choice = int(input("Enter task number to mark as completed: ")) - 1
        if 0 <= choice < len(tasks):
            tasks[choice]["completed"] = True
            save_tasks(tasks)
            print(f"✔️ Task '{tasks[choice]['task']}' marked as completed.")
        else:
            print("❌ Invalid task number.")
    except ValueError:
        print("⚠️ Please enter a valid number.")

def display_tasks(tasks):
    if not tasks:
        print("\n📂 No tasks available.")
    else:
        print("\n📋 To-Do List:")
        for i, task in enumerate(tasks, start=1):
            status = "✔️ Completed" if task["completed"] else "⏳ Pending"
            print(f"{i}. {task['task']} [{status}]")

def todo_manager():
    tasks = load_tasks()
    while True:
        print("\n--- To-Do List Manager ---")
        print("1. Add Task")
        print("2. Delete Task")
        print("3. Display Tasks")
        print("4. Mark Task as Completed")
        print("5. Exit")

        choice = input("Choose an option: ")
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            delete_task(tasks)
        elif choice == "3":
            display_tasks(tasks)
        elif choice == "4":
            mark_completed(tasks)
        elif choice == "5":
            print("👋 Exiting To-Do List Manager. Goodbye!")
            break
        else:
            print("⚠️ Invalid option. Try again.")

# Run the To-Do List Manager
todo_manager()
