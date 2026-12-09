class TodoList:
    def __init__(self):
        self.tasks = []

    def add(self, task_title):
        if not task_title.strip():
            raise ValueError("Task title cannot be empty")
        self.tasks.append(task_title)

    def view(self):
        return self.tasks.copy()

    def delete(self, task_title):
        self.tasks.remove(task_title)

# Task list feature: merged documentation
