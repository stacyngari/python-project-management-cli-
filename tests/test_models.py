import pytest

from models.person import Person
from models.user import User
from models.project import Project
from models.task import Task


def test_person():
    person = Person("Alex", "alex@gmail.com")
    assert person.name == "Alex"
    assert person.email == "alex@gmail.com"


def test_user():
    user = User("Alex", "alex@gmail.com")
    assert user.email == "alex@gmail.com"
    assert user.projects == []


def test_user_add_project():
    user = User("Alex", "alex@gmail.com")
    project = Project("Website", "Build a website", "2027-01-20", "alex@gmail.com")

    user.add_project(project)

    assert project in user.projects


def test_project():
    project = Project("Website", "Build a website", "2027-01-20", "alex@gmail.com")
    assert project.title == "Website"
    assert project.tasks == []


def test_project_title_validation():
    with pytest.raises(ValueError):
        Project("", "Build a website", "2027-01-20", "alex@gmail.com")


def test_task():
    task = Task("Build homepage", ["Alex", "Sarah"])
    assert task.status == "Pending"
    assert len(task.contributors) == 2

    task.complete()
    assert task.status == "Completed"


def test_invalid_task_status():
    task = Task("Build homepage")

    with pytest.raises(ValueError):
        task.status = "Started"


def test_add_contributor():
    task = Task("Build homepage")
    task.add_contributor("Alex")
    task.add_contributor("Sarah")

    assert task.contributors == ["Alex", "Sarah"]


def test_remove_contributor():
    task = Task("Build homepage", ["Alex", "Sarah"])
    task.remove_contributor("Sarah")

    assert task.contributors == ["Alex"]


def test_add_task_to_project():
    project = Project("Website", "Build a website", "2027-01-20", "alex@gmail.com")
    task = Task("Build homepage")

    project.add_task(task)

    assert task in project.tasks


def test_remove_task_from_project():
    project = Project("Website", "Build a website", "2027-01-20", "alex@gmail.com")
    task = Task("Build homepage")

    project.add_task(task)
    project.remove_task(task)

    assert task not in project.tasks

