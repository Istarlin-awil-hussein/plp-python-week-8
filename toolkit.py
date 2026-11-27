
# Personal Mini-Toolkit
# This program provides three useful tools.

print("Welcome to My Personal Mini-Toolkit!")

# Store tasks in a list
tasks = []

# Keep showing the menu until the user quits
while True:
    print("\n===== PERSONAL MINI-TOOLKIT =====")
    print("1. Simple Calculator")
    print("2. To-Do List")
    print("3. Number Checker")
    print("4. Quit")

    choice = input("Enter your choice: ")

    # Tool 1: Simple Calculator
    if choice == "1":
        num1 = float(input("Enter first number: "))
        num2 = float(input("Enter second number: "))

        print("Choose an operation: +, -, *, /")
        operation = input("Operation: ")

        if operation == "+":
            print(f"Result: {num1 + num2}")
        elif operation == "-":
            print(f"Result: {num1 - num2}")
        elif operation == "*":
            print(f"Result: {num1 * num2}")
        elif operation == "/":
            if num2 != 0:
                print(f"Result: {num1 / num2}")
            else:
                print("You cannot divide by zero!")
        else:
            print("Invalid operation.")

    # Tool 2: To-Do List
    elif choice == "2":
        while True:
            print("\n--- TO-DO LIST ---")
            print("1. Add task")
            print("2. View tasks")
            print("3. Remove task")
            print("4. Back to main menu")

            task_choice = input("Enter your choice: ")

            if task_choice == "1":
                task = input("Enter a task: ")
                tasks.append(task)
                print(f"Task '{task}' added successfully!")

            elif task_choice == "2":
                if len(tasks) == 0:
                    print("Your to-do list is empty.")
                else:
                    for number, task in enumerate(tasks, start=1):
                        print(f"{number}. {task}")

            elif task_choice == "3":
                if len(tasks) == 0:
                    print("There are no tasks to remove.")
                else:
                    for number, task in enumerate(tasks, start=1):
                        print(f"{number}. {task}")
                    try:
                        task_number = int(input("Enter task number to remove: "))
                        if 1 <= task_number <= len(tasks):
                            removed = tasks.pop(task_number - 1)
                            print(f"Removed: {removed}")
                        else:
                            print("Invalid task number.")
                    except ValueError:
                        print("Please enter a valid number.")

            elif task_choice == "4":
                break

            else:
                print("Invalid choice. Please try again.")

    # Tool 3: Number Checker
    elif choice == "3":
        try:
            number = int(input("Enter a number: "))

            if number % 2 == 0:
                print(f"{number} is an even number.")
            else:
                print(f"{number} is an odd number.")

            if number > 0:
                print("It is positive.")
            elif number < 0:
                print("It is negative.")
            else:
                print("It is zero.")

        except ValueError:
            print("Please enter a valid whole number.")

    # Quit the program
    elif choice == "4":
        print("Thank you for using my toolkit. Goodbye!")
        break

    # Handle invalid menu choices
    else:
        print(f"Sorry, '{choice}' is not a valid choice. Please try again.")
