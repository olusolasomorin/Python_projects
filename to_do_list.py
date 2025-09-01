# A to-do list application is a practical project that
#  helps users manage tasks efficiently. This application allows
#  users to add, remove, and view tasks while keeping track of
#  completed and pending activities. Learning to build a to-do
#  list enhances understanding of data structures, file
#  handling, and basic user interaction in Python.
#  This project will cover step-by-step implementation of a to
# do list application, user input handling, list operations, and
#  file handling for persistent storage.

#  Key Concepts of To-Do List in Python
#  Basic List Operations:
#  -Adding tasks
#  -Removing tasks
#  -Marking tasks as complete
#  -Displaying tasks
#  -User Input Handling:
#  -Using input() function
#  -Handling invalid inputs
#  File Handling:
#  -Storing tasks in a text file
#  -Retrieving saved tasks on program
#  restart
#  Functions in Python:
#  -Defining functions for task management
#  -Calling functions with user inputs

from to_do_list_Func import func


while True:
    print("Welcome to SPIE". center(60, " "))
    print("Options:\n1. Add Task\n2. View task\n3. Remove Task\n4. Exit")
    try:
        choice = input("Enter choice from (1-4): ")
        choice = int(choice)

        if choice == 1:
            while True:
                try:
                    tasks = input("Add task: ")
                    func.add_task(tasks)
                    choice1 = input("Do you want to add another tasks?\n1. Yes\n2. No\n Enter Choice: ")
                    choice1 = int(choice1)
                    if choice1 == 1:
                        continue 
                    elif choice1 == 2:
                        break
                    else:
                        print("Invalid input!")
                        break
                except Exception as e:
                    print("Error!")

        elif choice == 2:
            func.view_task()
        elif choice == 3:
            tasks = input("Enter task you want to remove: ")
            func.remove_task(tasks)
        elif choice == 4:
            print("Exiting....\nHave a nice day!")
            break
    except Exception as e:
        print("Error")
