
# creates a class for handling all tasks
class TaskManager:

    def __init__(self):
        self.tasks = []

    # create method for adding a new task
    def add_todo_task(self, task):
        self.tasks.append(task)

    # create method for deleting a created task
    def delete_todo_task(self, index):
        del self.tasks[index]

    # creates a method for editing a task
    def edit_todo_task(self, index, new_task):
        self.tasks[index] = new_task

    # create method for setting a task completed
    def complete_todo_task(self, index):
        self.tasks[index].completed = True