**Change Logs**

*V0.1*
- First version of the program

*V0.2*
- added the ability to complete tasks 
    - the user is now able to mark a task as completed if they change the "completed" field in that task.
- added the ability to update existing tasks
    - the user is now able to change the name or priority of extisting tasks by choosing the "update" option from the main menu

*V0.2.1*
- added input validation

*V0.2.2*
- refactored the code into multiple files
    - added task_manager.py, config.py and storage.py, each holding the corresponding functions.
-fixed a bug where the change_priority function did not have input validation