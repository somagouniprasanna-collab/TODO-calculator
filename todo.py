# Initialize TODO list
tasks = []

# Function to show tasks
def show_tasks():
    if not tasks:
        print("Your TODO list is empty.")
    else:
        print("Your TODO List:")
        for i, t in enumerate(tasks, 1):
            print(f"{i}. {t}")

# Function to add task
def add_task():
    task = input("Enter a task to add: ")
    tasks.append(task)
    print(f"Task '{task}' added.")

# Function to remove task
def remove_task():
    show_tasks()
    if tasks:
        try:
            index = int(input("Enter task number to remove: "))
            removed = tasks.pop(index - 1)
            print(f"Task '{removed}' removed.")
        except (ValueError, IndexError):
            print("Invalid task number!")

# Calculator function
def calculator():
    try:
        a = float(input("Enter first number: "))
        b = float(input("Enter second number: "))
        op = input("Select operation (+, -, *, /): ")
        if op == "+":
            print(f"Result: {a + b}")
        elif op == "-":
            print(f"Result: {a - b}")
        elif op == "*":
            print(f"Result: {a * b}")
        elif op == "/":
            if b != 0:
                print(f"Result: {a / b}")
            else:
                print("Cannot divide by zero!")
        else:
            print("Invalid operation!")
    except ValueError:
        print("Invalid number!")

# Main menu loop
while True:
    print("\n--- TODO & Calculator Menu ---")
    print("1. Show TODO list")
    print("2. Add TODO task")
    print("3. Remove TODO task")
    print("4. Calculator")
    print("5. Exit")
    
    choice = input("Enter your choice: ")
    
    if choice == "1":
        show_tasks()
    elif choice == "2":
        add_task()
    elif choice == "3":
        remove_task()
    elif choice == "4":
        calculator()
    elif choice == "5":
        print("Exiting program...")
        break
    else:
        print("Invalid choice!")