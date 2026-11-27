import json
import os

TASK_FILE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "tasks.json")


# ---------- FILE HANDLING ----------

def load_tasks():
    """Load tasks from the JSON file."""
    if not os.path.exists(TASK_FILE):
        return []

    try:
        with open(TASK_FILE, "r", encoding="utf-8") as file:
            tasks = json.load(file)
            if not isinstance(tasks, list):
                raise ValueError("The tasks file must contain a JSON list.")
            return tasks
    except (json.JSONDecodeError, OSError, ValueError) as error:
        print(f"Error loading tasks: {error}")
        return []


def save_tasks(tasks):
    """Save tasks to the JSON file."""
    try:
        with open(TASK_FILE, "w", encoding="utf-8") as file:
            json.dump(tasks, file, indent=4, ensure_ascii=False)
        return True
    except OSError as error:
        print(f"Error saving tasks: {error}")
        return False


# ---------- TASK LOGIC ----------

def add_task(tasks):
    title = input("Enter task name: ").strip()

    if not title:
        print("Task name cannot be empty!")
        return

    task = {
        "id": max((task.get("id", 0) for task in tasks), default=0) + 1,
        "title": title,
        "completed": False
    }

    tasks.append(task)
    if save_tasks(tasks):
        print("Task added successfully!")


def view_tasks(tasks):
    if not tasks:
        print("\nYour task list is empty.")
        return

    print("\n========== YOUR TASKS ==========")
    for task in tasks:
        status = "Completed" if task.get("completed", False) else "Pending"
        print(f'ID: {task.get("id")} | Task: {task.get("title")} | Status: {status}')
    print("================================")


def delete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to delete: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for index, task in enumerate(tasks):
        if task.get("id") == task_id:
            removed_task = tasks.pop(index)
            if save_tasks(tasks):
                print(f'Task "{removed_task.get("title")}" deleted successfully!')
            return

    print("Task ID not found.")


def complete_task(tasks):
    view_tasks(tasks)
    if not tasks:
        return

    try:
        task_id = int(input("Enter task ID to mark as completed: "))
    except ValueError:
        print("Please enter a valid number.")
        return

    for task in tasks:
        if task.get("id") == task_id:
            if task.get("completed", False):
                print("This task is already completed.")
            else:
                task["completed"] = True
                if save_tasks(tasks):
                    print("Task marked as completed!")
            return

    print("Task ID not found.")


# ---------- MAIN MENU ----------

def main():
    tasks = load_tasks()

    while True:
        print("\n========== TO-DO LIST MANAGER ==========")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Delete Task")
        print("4. Mark Task as Completed")
        print("5. Exit")
        print("========================================")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            view_tasks(tasks)
        elif choice == "3":
            delete_task(tasks)
        elif choice == "4":
            complete_task(tasks)
        elif choice == "5":
            print("Thank you for using To-Do List Manager!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
