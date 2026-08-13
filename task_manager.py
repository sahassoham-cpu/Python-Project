from storage import load_tasks, save_tasks


def get_tasks():
    """
    Get all tasks from storage.
    """
    return load_tasks()


def add_task(task_name):
    """
    Add a new task.
    """

    tasks = load_tasks()

    new_task = {
        "name": task_name,
        "completed": False
    }

    tasks.append(new_task)

    save_tasks(tasks)

    print("Task added successfully!")


def show_tasks():
    """
    Display all tasks.
    """

    tasks = load_tasks()

    if not tasks:
        print("\nNo tasks available.")
        return

    print("\n------ YOUR TASKS ------")

    for index, task in enumerate(tasks, start=1):

        if task["completed"]:
            status = "Completed"
        else:
            status = "Pending"

        print(f"{index}. {task['name']} - {status}")


def complete_task(task_number):
    """
    Mark a task as completed.
    """

    tasks = load_tasks()

    if not tasks:
        print("No tasks available.")
        return

    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    tasks[task_number - 1]["completed"] = True

    save_tasks(tasks)

    print("Task marked as completed!")


def delete_task(task_number):
    """
    Delete a task.
    """

    tasks = load_tasks()

    if not tasks:
        print("No tasks available.")
        return

    if task_number < 1 or task_number > len(tasks):
        print("Invalid task number.")
        return

    deleted_task = tasks.pop(task_number - 1)

    save_tasks(tasks)

    print(f"Task '{deleted_task['name']}' deleted successfully!")