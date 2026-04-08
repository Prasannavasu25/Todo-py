todo_list = []

def add_Task():
    task = input("Enter a Task: ")

    todo_list.append({"Task": task, "status": "pending"})
    print("New task added successfully!")

def view_Task():
    if len(todo_list) == 0:
        print("No tasks available")
    else:
        for i, task in enumerate(todo_list):
            print(i + 1, task["Task"], "-", task["status"])

def remove_Task():
    view_Task()
    num = int(input("Enter task number to delete: "))
    if 0 < num <= len(todo_list):
        todo_list.pop(num - 1)
        print("Task deleted!")
    else:
        print("Invalid task number")

def mark_done():
    view_Task()
    num = int(input("Enter task number to mark as done: "))
    if 0 < num <= len(todo_list):
        todo_list[num - 1]["status"] = "completed"
        print("Task marked as completed!")
    else:
        print("Invalid task number")

def menu():
    while True:
        print("\n*** MAIN MENU ***")
        print("1. Add Task")
        print("2. View Task")
        print("3. Remove Task")
        print("4. Mark as Completed")
        print("5. Exit")

        choice = int(input("Enter your choice: "))

        if choice == 1:
            add_Task()
        elif choice == 2:
            view_Task()
        elif choice == 3:
            remove_Task()
        elif choice == 4:
            mark_done()
        elif choice == 5:
            print("Exiting from the program.....")
            break
        else:
            print("Invalid input, Try again")

menu()