# class for task
class Task:
    def __init__(self, title, date, time):
        self.title = title
        self.completed = False
        self.time = time
        self.date = date