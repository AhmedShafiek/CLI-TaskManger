**CLI-TaskManager**

## Description
*A simple command-line task manager built with Python. It allows users to create, view, update, complete, and delete tasks, with persistent storage using JSON.*


## Features
- Create tasks with unique IDs.
- View all existing tasks.
- Delete tasks.
- Mark tasks as completed.
- Update task names and priorities.
- Assign priorities (High, Medium, Low)
- Persistent storage using JSON.
- Input validation
- Tasks stored locally in a JSON file.


## Project structure
- main.py -> Main application entry point and user interface.
- task_manager.py -> Handles task operations and application logic.
- storage.py -> Handles reading and writing task data.
- config.py -> Stores shared configuration, such as task priorities.
- data.json -> Stores task data locally and is created automatically if it doesn't exist.

## Requirments
- Python 3.x
*No external libraries are required.*

## How to Run
1. Clone this repository.
2. Navigate to the project directory.
3. Run the following command:
    - python main.py