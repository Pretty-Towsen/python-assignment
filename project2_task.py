FILE_NAME = "tasks.txt"


def add_task():
    task = input("Enter task: ")

    with open(FILE_NAME, "a") as file:
        file.write(task + " - Not Completed\n")

    print("Task added")


def view_tasks():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        if not tasks:
            print("No tasks available")
        else:
            for p, task in enumerate(tasks, 1):
                print(p, task.strip())

    except FileNotFoundError:
        print("No tasks found")


def complete_task():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        for p, task in enumerate(tasks, 1):
            print(p, task.strip())

        num = int(input("Enter task number to mark completed: "))

        tasks[num-1] = tasks[num-1].replace("Not Completed", "Completed")

        with open(FILE_NAME, "w") as file:
            file.writelines(tasks)

        print("Task marked as completed")

    except FileNotFoundError:
        print("File not found")
    except (ValueError, IndexError):
        print("Invalid task number")


def delete_task():
    try:
        with open(FILE_NAME, "r") as file:
            tasks = file.readlines()

        for p, task in enumerate(tasks, 1):
            print(p, task.strip())

        num = int(input("Enter task number to delete: "))

        tasks.pop(num-1)

        with open(FILE_NAME, "w") as file:
            file.writelines(tasks)

        print("Task deleted")

    except FileNotFoundError:
        print("File not found")
    except (ValueError, IndexError):
        print("Invalid task number")


def menu():
    while True:
        print("\nTo-Do List App")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Mark Task Completed")
        print("4. Delete Task")
        print("5. Exit")

        try:
            choice = int(input("Enter choice: "))

            if choice == 1:
                add_task()
            elif choice == 2:
                view_tasks()
            elif choice == 3:
                complete_task()
            elif choice == 4:
                delete_task()
            elif choice == 5:
                print("Goodbye")
                break
            else:
                print("Invalid choice")

        except ValueError:
            print("Enter a valid number")


menu()