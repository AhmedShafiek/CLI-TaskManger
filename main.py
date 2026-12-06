from storage import load_tasks
from task_manager import add_task,remove_task,complete_task,update_task
from config import priorities

#a function that loops through the data in the json file and prints it to the user in the terminal
def show_tasks():
    #loading the existing data into a variable
    data = load_tasks()
    #looping through the data and printing it to the user
    print("----tasks----")
    for task in data:
        
        print(f"{task['id']}: {task['name']} | {priorities[task['priority']]} | Completed: {task['completed']}")
    print("--------------")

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
            show_tasks()
            remove_task()
        case 4:
            show_tasks()
            complete_task()
        case 5:
            show_tasks()
            update_task()
        case 6:
            exit()
        case _:
            print("Please choose a valid option")

#main program loop
def main():
    while True:
        choosemenu(printmenu())

if __name__ == "__main__":
    main()