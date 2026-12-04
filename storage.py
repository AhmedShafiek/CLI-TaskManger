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