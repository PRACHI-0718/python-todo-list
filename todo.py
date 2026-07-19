# Function to add tasks to the list
def add_task(tasks):
    num = int(input("Enter the number tasks you want to Enter : "))
    for i in range(num):
        add = input("Enter a Task to add : ")
        tasks.append(add)
    
    print("Tasks added succsessfully!\n")

    view_task(tasks)

# Function to display all tasks
def view_task(tasks):
    if not tasks:
        print("No tasks available.")
    else:
        print("=========== Tasks ==========")
        l = len(tasks)
        for i in range(l):
            print(i+1 , tasks[i])
        
        print("Tasks shown successfully.\n")

# Function to remove a task
def remove_task(tasks):
    rem = input("Enter a task to remove : ")
    if rem in tasks:
        tasks.remove(rem)
        print("Task removed successfully!\n")
    else:
        print("Task not found.\n")

    view_task(tasks)

# Display the main menu
def menu():
    print("========== TO-DO LIST ==========")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Remove Tasks")
    print("4. Exit")

# Stores all tasks
tasks = []

# Main program loop 
while True:
    menu()
    choice = int(input("Choose : "))

    if choice == 1:
        add_task(tasks)
    elif choice == 2:
        view_task(tasks)
    elif choice == 3:
        remove_task(tasks)
    elif choice == 4:
        print("Goodbye!")
        break
    else:
        print("Please enter a valid choice!")
