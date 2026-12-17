
class Task:
    def __init__(self, title, contributors=None):
        self.title = title
        self.contributors = contributors if contributors else []
        self.status = "Pending"

    @property
    def status(self):
        return self._status

    @status.setter
    def status(self, value):
        if value not in ["Pending", "Completed"]:
            raise ValueError("Invalid task status")
        self._status = value

    def add_contributor(self, name):
        if name not in self.contributors:
            self.contributors.append(name)

    def remove_contributor(self, name):
        if name in self.contributors:
            self.contributors.remove(name)

    def complete(self):
        self.status = "Completed"

    def __str__(self):
        contributors = ", ".join(self.contributors)
        return f"{self.title} - {self.status} - {contributors}"

