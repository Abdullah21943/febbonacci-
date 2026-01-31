tasks = []

def add_task(task):
    """Add a new task to the list."""
    tasks.append({'task': task, 'completed': False})

def mark_completed(index):
    """Mark a task as completed by its index."""
    if 0 <= index < len(tasks):
        tasks[index]['completed'] = True
    else:
        print("Invalid task number.")

def display_tasks():
    """Display all tasks with their completion status."""
    if not tasks:
        print("No tasks in the list.")
    else:
        print("\nCurrent Tasks:")
        for i, t in enumerate(tasks, start=1):
            status = "Done" if t['completed'] else "Not done"
            print(f"{i}. {t['task']} - {status}")

def main():
    """Main loop for the To-Do List Manager."""
    while True:
        print("\nTo-Do List Manager")
        print("1. Add Task")
        print("2. Mark Task as Completed")
        print("3. Display Tasks")
        print("4. Exit")
        choice = input("Choose an option (1-4): ")

        if choice == '1':
            task = input("Enter the task: ")
            add_task(task)
        elif choice == '2':
            display_tasks()
            try:
                idx = int(input("Enter task number to mark as completed: ")) - 1
                mark_completed(idx)
            except ValueError:
                print("Please enter a valid number.")
        elif choice == '3':
            display_tasks()
        elif choice == '4':
            print("Exiting To-Do List Manager. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()
