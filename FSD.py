import json
import os
from datetime import datetime, timedelta

FILENAME = "tasks.json"

# Load tasks from file
def load_tasks():
    if os.path.exists(FILENAME):
        with open(FILENAME, "r") as f:
            return json.load(f)
    return []

# Save tasks to file
def save_tasks(tasks):
    with open(FILENAME, "w") as f:
        json.dump(tasks, f, indent=4)

# Add a new task
def add_task(tasks):
    description = input("Enter task description: ")
    due_date = input("Enter due date (YYYY-MM-DD): ")
    priority = input("Enter priority (High/Medium/Low): ")
    task = {
        "description": description,
        "due_date": due_date,
        "priority": priority,
        "completed": False
    }
    tasks.append(task)
    save_tasks(tasks)
    print("Task added successfully!")
# View all tasks
def view_tasks(tasks):
    if not tasks:
        print("No tasks found.")
        return
    print("\nYour Tasks:")
    for i, task in enumerate(tasks, start=1):
        status = "Done" if task["completed"] else "Pending"
        print(f"{i}. {task['description']} | Due: {task['due_date']} | Priority: {task['priority']} | {status}")

# Mark task as complete
def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return
    try:
        task_num = int(input("Enter task number to mark complete: "))
        tasks[task_num - 1]["completed"] = True
        save_tasks(tasks)
        print("Task marked as complete!")
    except (ValueError, IndexError):
        print("Invalid choice.")

# Sort tasks by deadline
def sort_by_deadline(tasks):
    try:
        tasks.sort(key=lambda x: datetime.strptime(x["due_date"], "%Y-%m-%d"))
        print("Tasks sorted by deadline.")
        save_tasks(tasks)
    except Exception as e:
        print("Error sorting tasks:", e)

# Show reminders for tasks due soon
def show_reminders(tasks):
    today = datetime.today().date()
    tomorrow = today + timedelta(days=1)
    print("\nReminders:")
    found = False
    for task in tasks:
        if not task["completed"]:
            try:
                due_date = datetime.strptime(task["due_date"], "%Y-%m-%d").date()
                if due_date == today:
                    print(f"TODAY: {task['description']} (Priority: {task['priority']})")
                    found = True
                elif due_date == tomorrow:
                    print(f"Due Tomorrow: {task['description']} (Priority: {task['priority']})")
                    found = True
            except Exception:
                continue
    if not found:
        print("No urgent tasks due today or tomorrow.")

# Main menu
def main():
    tasks = load_tasks()

    # Show reminders on startup
    show_reminders(tasks)

    while True:
        print("\n--- CLI To-Do List ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Complete")
        print("4. Sort by Deadline")
        print("5. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            sort_by_deadline(tasks)
        elif choice == "5":
            print("Exiting. Tasks saved.")
            break
        else:
            print("Invalid choice. Try again.")
if __name__ == "__main__":
    main()