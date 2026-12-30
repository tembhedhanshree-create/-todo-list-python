# To Do List Project
tasks = []

while True:
    print("\n--- TO DO LIST ---")
    print("1. Add Task")
    print("2. View Task")
    print("3. Delete Task")
    print("4. Exit")

    ch = int(input("Enter choice: "))

    if ch == 1:
        t = input("Enter task: ")
        tasks.append(t)
        print("Task added")

    elif ch == 2:
        print("Your Tasks:")
        for i in range(len(tasks)):
            print(i+1, tasks[i])

    elif ch == 3:
        n = int(input("Enter number to delete: "))
        tasks.pop(n-1)
        print("Task deleted")

    elif ch == 4:
        print("Thank you")
        break

    else:
        print("Wrong choice")
