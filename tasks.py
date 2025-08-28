# todolist.py
# A simple command-line to-do list application


import os

tasks = []


def load_tasks():
    if os.path.exists("tasks.txt"):
        with open("tasks.txt", "r") as file:
            for line in file:
                tasks.append(line.strip())


def save_tasks():
    with open("tasks.txt", "w") as file:
        for task in tasks:
            file.write(task + "\n")


def show_menu():
    print("\n==========RYAN'S TO-DO LIST==========")
    print("1. View To-Do List")
    print("2. Add Task")
    print("3. Remove Task")
    print("4. Exit")


def add_task():
    task = input("Enter a new task: ")
    tasks.append(task)
    print(f"SUCCESS: '{task}' has been added to your to-do list.")


def view_tasks():
    if not tasks:
        print("Your to-do list is empty.")
    else:
        print("\nYour To-Do List:")
        for idx, task in enumerate(tasks, start=1):
            print(f"{idx}. {task}")


def remove_task():
    view_tasks()
    if tasks:
        try:
            task_num = int(input("Enter the task number to remove: "))
            if 1 <= task_num <= len(tasks):
                removed_task = tasks.pop(task_num - 1)
                print(
                    f"SUCCESS: '{removed_task}' has been removed from your to-do list.")
            else:
                print("ERROR: Invalid task number.")
        except ValueError:
            print("ERROR: Please enter a valid number.")


load_tasks()
# Main Loop
while True:
    show_menu()
    choice = input("Choose an option (1-4): ")

    if choice == '1':
        view_tasks()
    elif choice == '2':
        add_task()
        save_tasks()
    elif choice == '3':
        remove_task()
        save_tasks()
    elif choice == '4':
        print("Exiting the to-do list application. Goodbye!")
        save_tasks()
        break
    else:
        print("ERROR: Invalid choice. Please select a valid option.")
