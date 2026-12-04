import json
from pathlib import Path

#variables for the data and file path for the json file
global file_path
global data
file_path = Path(__file__).resolve().parent
file_path = file_path / "data.json"
#checks if the file exists or not, if it doesn't it creates an empty file
if not file_path.exists():
    with open(file_path,"w") as file:
            file.write("[]")

#a dictionary to convert priority numbers to their respective word representation
priorities = {
    1 : "High",
    2 : "Medium",
    3 : "Low"
}

#a function that returns the data loaded from the json file
def load_tasks():
    with open(file_path,"r",encoding="utf-8") as file:
        data = json.load(file)
    return data

#a function that saves the data into the json file
def save_tasks(data):
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(data,file,indent=4)

#a function that checks whether there are no tasks
def file_empty():
    data = load_tasks()
    if not data:
        return True
    else:
        return False

#a function that loops through the data in the json file and prints it to the user in the terminal
def show_tasks():
    #loading the existing data into a variable
    data = load_tasks()
    #looping through the data and printing it to the user
    print("----tasks----")
    for task in data:
        
        print(f"{task['id']}: {task['name']} | {priorities[task['priority']]} | Completed: {task['completed']}")
    print("--------------")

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
    name = input("Enter task name: ").strip()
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
        show_tasks()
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

# a function to make the user able to change the "completed" field in the json file
def complete_task():
    #checking if the file is empty
    if not file_empty():
        #printing the current task list to the terminal and loading the data into a variable
        show_tasks()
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
                    break
                else:
                    print(f"Please enter a valid ID")
                #saving the new data into the json file    
                save_tasks(data)
            except ValueError:
                print("Please enter an ID")
        
    #if the user tries to mark a task as completed when the task list is empty
    else:
        print(f"Task list is empty.")

#a function that prints the main menu to the user
def printmenu():
    while True:
        try:
            print("===================")
            print("Enter an option: ")
            print("1: Show tasks")
            print("2: Add a task")
            print("3: Remove a task")
            print("4: Mark a task as completed")
            print("5: Update a task")
            print("6: Quit")
            print("===================")
            choice = input()
            return int(choice)
        except ValueError:
            print("Please enter a valid option")


#a function that allows the user to choose an option from the main menu
def choosemenu(option: int):
    match option:
        case 1:
            show_tasks()
        case 2:
            add_task()
        case 3:
            remove_task()
        case 4:
            complete_task()
        case 5:
            update_task()
        case 6:
            exit()
        case _:
            print("Please choose a valid option")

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
            #printing the task list to the user
            show_tasks()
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
        current_task['name'] = input("Enter the new name: ")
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
        current_task['priority'] = int(input("Enter the new priority (1:High, 2:Medium, 3:Low): "))
    else:
        print(f"Please enter a valid ID")
    #saving the new data
    save_tasks(data)

#main program loop
while True:
    choosemenu(printmenu())