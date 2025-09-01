# Function to collect user tasks
task_to_do = []
def add_task(tasks):
    task_to_do.append(tasks)
    print(task_to_do)

# Function to remove task
def remove_task(tasks):
    if tasks in task_to_do:
        task_to_do.remove(tasks)
        print(f"{tasks} removed successfully")
    else:
        print("Task not found!")

# Function to view tasks
def view_task():
    if task_to_do:
        print("Your tasks:")
        for task, tasks in enumerate(task_to_do, 1):
            print(f"{task}. {tasks}")
    else:
        print("Tasks empty!")