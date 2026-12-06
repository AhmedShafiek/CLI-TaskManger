from storage import load_tasks, save_tasks, file_empty
from config import priorities

#a function that creates a new task
def create_task(name:str, priority:int):
    #loading the current data into a variable
    data = load_tasks()
    #finding the next available id for the created task
    ids = [task['id'] for task in data]
    max_id = max(ids, default=0)
    #creating the task and returning it
    task = {"id":max_id + 1, "name":name,"priority":priority, "completed":False}
    return task

#a function that adds a created task using the create_task() function to the json file
def add_task():
    #a loop that checks if the name the user enteres is empty
    while True:
        name = input("Enter task name: ").strip()
        if name == "":
            print("Please enter a name")
        else:
            break

    while True:
        try:
            priority = int(input("Enter task priority (1: High, 2:Medium 3:Low): "))
            if priority not in priorities:
                print("Please enter a valid number")
            else:
                task =create_task(name,priority)
                data = load_tasks()
                data.append(task)
                save_tasks(data)
                break
        except ValueError:
            print("Please enter a number")

#a function that allows the user to remove a task from the json file
def remove_task():
    if not file_empty():
        data = load_tasks()
        while True:
            try:
                task_id = int(input("Enter the ID of the task you would like to remove: "))
                if find_task(task_id,data) == None:
                    print("Please enter a valid ID")
                else:
                    new_data = [task for task in data if task['id'] != task_id]
                    if len(new_data) == len(data):
                        print("Please enter a valid ID.")
                    else:
                        save_tasks(new_data)
                        print(f"Task {task_id} removed successfully.")
                        break
            except ValueError:
                print("Please enter an ID")
    else:
        print("You don't have any tasks.")

#a function that finds a specefic task in data by it's ID
def find_task(task_id, data):
    for task in data:
        if task['id'] == task_id:
            found_task = task
            return found_task
    else:
        return None

#a function that allows the user to update the name or priority field in a task
def update_task():
    #checking if the task list is empty
    if not file_empty():
        #saving the data into a variable
        data = load_tasks()
        #getting the id of the task and and which field to change from the user
        while True:
            #Input validation
            try:
                task_id = int(input("Enter the ID of the task you want to update: "))
                if find_task(task_id,data) == None:
                    print("Please Enter a valid ID")
                else:
                    choice = int(input("Enter the number for the field you want to change (1:Name 2:Priority): "))
                    match choice:
                        case 1:
                            change_name(task_id)
                            break
                        case 2:
                            change_priority(task_id)
                            break
                        case _:
                            print(f"Please enter a valid option")
            except ValueError:
                print("Please enter a valid ID")
    else:
        print(f"Task list is empty.")

#a function that allows the user to change the name of a task
def change_name(task_id):
    #loading the data into a variable
    data = load_tasks()
    #making a variable to hold the task the user wants
    current_task = find_task(task_id,data)
    if current_task != None:
        while True:
            #a loop that checks if the name the user entered is empty
            current_name = input("Enter the new name: ").strip()
            if current_name == "":
                print("Please enter a name")
            else:
                current_task['name'] == current_name
                break
    else:
        print(f"Please enter a valid ID")
    #saving the new data
    save_tasks(data)

#a function that allows the user to change the priority of a task
def change_priority(task_id):
    #loading the data into a variable
    data = load_tasks()
    #making a variable to hold the task the user wants
    current_task = find_task(task_id,data)
    if current_task != None:
        while True:
            try:
                priority = int(input("Enter the new priority (1:High, 2:Medium, 3:Low): "))
                if priority not in priorities:
                    print("Please enter a valid option")
                else:
                    current_task['priority'] = priority
                    break
            except ValueError:
                print("Please enter a valid option")
    else:
        print(f"Please enter a valid ID")
    #saving the new data
    save_tasks(data)

# a function to make the user able to change the "completed" field in the json file
def complete_task():
    #checking if the file is empty
    if not file_empty():
        data = load_tasks()
        #prompting the user for the ID of the task they want to mark as completed
        while True:
            try:
                task_id = int(input("Enter the ID of the task you would like to mark as compelted: "))
                #finding the task the user gave the ID for and changing it's completed section to True
                current_task = find_task(task_id,data)
                if current_task != None:
                    current_task['completed'] = True
                    print(f"Task {task_id} marked as completed.")
                    save_tasks(data)
                    break
                else:
                    print(f"Please enter a valid ID")
                #saving the new data into the json file    
            except ValueError:
                print("Please enter an ID")
        
    #if the user tries to mark a task as completed when the task list is empty
    else:
        print(f"Task list is empty.")