
from models.person import Person


class User(Person):
    def __init__(self, name, email):
        super().__init__(name, email)
        self.projects = []

    def add_project(self, project):
        self.projects.append(project)

    def __str__(self):
        return f"{self.name} - {len(self.projects)} projects"
