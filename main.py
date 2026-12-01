import json
from pathlib import Path

global file_path
global data
file_path = Path(__file__).resolve().parent
file_path = file_path / "data.json"
if not file_path.exists():
    with open(file_path,"w") as file:
            file.write("[]")

priorities = {
    1 : "High",
    2 : "Medium",
    3 : "Low"
}

def load_tasks():
    with open(file_path,"r",encoding="utf-8") as file:
        data = json.load(file)
    return data

def save_tasks(data):
    with open(file_path,"w",encoding="utf-8") as file:
        json.dump(data,file,indent=4)

def file_empty():
    data = load_tasks()
    if not data:
        return True
    else:
        return False


def show_tasks():
    data = load_tasks()
    print("----tasks----")
    for task in data:
        
        print(f"{task['id']}: {task['name']} | {priorities[task['priority']]}")
    print("--------------")


def create_task(name:str, priority:int):
    data = load_tasks()
    ids = [task['id'] for task in data]
    max_id = max(ids, default=0)
    task = {"id":max_id + 1, "name":name,"priority":priority}
    return task

def add_task():
    name = input("Enter task name: ")
    priority = int(input("Enter task priority (1: High, 2:Medium 3:Low): "))

    task =create_task(name,priority)
    data = load_tasks()
    data.append(task)
    save_tasks(data)

def remove_task():
    if not file_empty():
        show_tasks()
        data = load_tasks()
        task_id = int(input("Enter the id of the task you would like to remove: "))

        new_data = [task for task in data if task['id'] != task_id]
        if len(new_data) == len(data):
            print("Please enter a valid ID.")
        else:
            save_tasks(new_data)
            print(f"Task {task_id} removed successfully.")
    else:
        print("You don't have any tasks.")

def printmenu():
    print("===================")
    print("Enter an option: ")
    print("1: Show tasks")
    print("2: Add a task")
    print("3: Remove a task")
    print("4: Quit")
    print("===================")
    choice = input()
    return int(choice)

def choosemenu(option: int):
    match option:
        case 1:
            show_tasks()
        case 2:
            add_task()
        case 3:
            remove_task()
        case 4:
            exit()
        case _:
            print("Please choose a valid option")

def find_task(task_id):
    data = load_tasks()
    found_task = [task for task in data if(task_id == task['id'])]
    if found_task:
        return found_task
    else:
        return None


while True:
    choosemenu(printmenu())