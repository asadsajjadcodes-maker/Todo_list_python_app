# Todo List App
# This is a simple todo list app that allows users to add tasks and view their tasks. The tasks are stored in a text file called "tasks.txt".
# Author : Asad Sajjad

TASKS_FILE = "tasks.txt"


# Read all tasks, returning an empty list if tasks.txt does not exist yet
def read_tasks():
    try:
        with open(TASKS_FILE) as f :
            return f.readlines()
    except FileNotFoundError:
        return []


# Ask for a whole number, returning None if the input is not a number
def ask_number(prompt):
    try:
        return int(input(prompt))
    except ValueError:
        return None


# Main menu
while True:
    print("\nTodo List App")
    print("1. Add a task")
    print("2. View tasks")
    print("3. Delete a task")
    print("4. Exit")

# Get user input
    choice = ask_number("\nEnter your choice: ")

# Add a task
    if choice == 1 :
        task = input("Enter a task: ").strip().lower()
        if not task :
            print("Task can not be empty.")
            continue
        with open(TASKS_FILE, "a") as f:
            f.write(task + "\n")

# View tasks
    elif choice == 2 :
        tasks = read_tasks()
        if not tasks :
            print("No tasks found.")
        else :
            for i, task in enumerate(tasks, start=1): # Print each task with its number
                print(f"{i}. {task.strip()}") # Strip the newline character from the end of each task


# Delete a task
    elif choice == 3 :
        tasks = read_tasks()
        if not tasks :
            print("No tasks found.")
            continue
        for i, task in enumerate(tasks, start=1) :
            print(f"{i}. {task.strip()}")
        task_number = ask_number("Enter the task number to delete: ")
        if task_number is not None and 0 < task_number <= len(tasks) : # Check if the task number is valid
            del tasks[task_number - 1] # Delete the task from the list
            with open(TASKS_FILE, "w") as f :
                f.writelines(tasks)
        else :
            print("Invalid task number.")

# Exit
    elif choice == 4 :
        print("Goodbye!")
        break
# Invalid choice
    else :
        print("Invalid choice. Please enter a number between 1 and 4.")
        
