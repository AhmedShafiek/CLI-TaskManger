**Change Logs**

*V0.1*
- First version of the program

*V0.2*
- added the ability to complete tasks 
    - the user is now able to mark a task as completed if they change the "completed" field in that task.
- added the ability to update existing tasks
    - the user is now able to change the name or priority of existing tasks by choosing the "update" option from the main menu

*V0.2.1*
- added input validation

*V0.2.2*
- refactored the code into multiple files
    - added task_manager.py, config.py and storage.py, each holding the corresponding functions.
- fixed a bug where the change_priority function did not have input validation

*V0.2.3*
- fixed a bug where the user could assign an empty name to a task in change_name() and add_task() (task_manager.py)
- fixed a bug where the change_priority() function could crash the script if the user inserted a string instead of an integer (task_manager.py)
- added main() entry point
- updated the readme.md file

*V0.2.4*
- fixed a bug where change_name() did not actually change (task_manager.py)