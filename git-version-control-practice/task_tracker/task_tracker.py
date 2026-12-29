"""A tiny command-line task tracker."""


def add_task(tasks, title):
    title = title.strip()
    if not title:
        raise ValueError("Task title cannot be empty.")
    tasks.append({"title": title, "done": False})


def list_tasks(tasks):
    if not tasks:
        print("No tasks yet.")
        return
    for index, task in enumerate(tasks, start=1):
        status = "✓" if task["done"] else " "
        print(f"{index}. [{status}] {task['title']}")


def complete_task(tasks, task_number):
    if task_number < 1 or task_number > len(tasks):
        raise IndexError("Invalid task number.")
    tasks[task_number - 1]["done"] = True


def main():
    tasks = []
    while True:
        print("\n--- Task Tracker ---")
        print("1. Add task")
        print("2. List tasks")
        print("3. Complete task")
        print("4. Exit")
        choice = input("Choose an option: ").strip()

        try:
            if choice == "1":
                add_task(tasks, input("Enter task: "))
                print("Task added.")
            elif choice == "2":
                list_tasks(tasks)
            elif choice == "3":
                list_tasks(tasks)
                number = int(input("Task number to complete: "))
                complete_task(tasks, number)
                print("Task completed.")
            elif choice == "4":
                print("Goodbye!")
                break
            else:
                print("Please choose 1, 2, 3, or 4.")
        except (ValueError, IndexError) as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
