from task_manager import (
    add_task,
    show_tasks,
    complete_task,
    delete_task
)


def display_menu():
    """
    Display the application menu.
    """

    print("\n========================")
    print("       TO-DO LIST")
    print("========================")
    print("1. Show Tasks")
    print("2. Add Task")
    print("3. Complete Task")
    print("4. Delete Task")
    print("5. Exit")
    print("========================")


def main():
    """
    Main application function.
    """

    while True:

        display_menu()

        choice = input("Enter your choice: ")

        if choice == "1":

            show_tasks()

        elif choice == "2":

            task_name = input("Enter task name: ")

            if task_name.strip():
                add_task(task_name)
            else:
                print("Task name cannot be empty.")

        elif choice == "3":

            try:
                task_number = int(
                    input("Enter task number to complete: ")
                )

                complete_task(task_number)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "4":

            try:
                task_number = int(
                    input("Enter task number to delete: ")
                )

                delete_task(task_number)

            except ValueError:
                print("Please enter a valid number.")

        elif choice == "5":

            print("Thank you for using To-Do List!")
            break

        else:

            print("Invalid choice. Please try again.")



    main()