tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Add Task\n2. View Tasks\n3. Delete Task\n4. Exit")
    choice = input("Select an option (1-4): ")

    if choice == '1':
        task = input("Enter task name: ")
        tasks.append(task)
        print(f"Added: '{task}'")
    elif choice == '2':
        if not tasks:
            print("Your list is empty.")
        else:
            print("\nYour Tasks:")
            for index, task in enumerate(tasks, start=1):
                print(f"{index}. {task}")
    elif choice == '3':
        if tasks:
            task_num = int(input("Enter task number to remove: "))
            if 0 < task_num <= len(tasks):
                removed = tasks.pop(task_num - 1)
                print(f"Removed: '{removed}'")
            else:
                print("Invalid task number.")
    elif choice == '4':
        print("Goodbye!")
        break