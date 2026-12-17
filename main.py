
import argparse
from datetime import datetime

from rich.console import Console
from rich.table import Table

from models.user import User
from models.project import Project
from models.task import Task
from utils.storage import load_data, save_data


console = Console()


def add_user(args):
    data = load_data()

    if any(user["email"].lower() == args.email.lower() for user in data["users"]):
        console.print("User already exists.", style="red")
        return

    user = User(args.name, args.email)

    data["users"].append({
        "name": user.name,
        "email": user.email
    })

    save_data(data)
    console.print(f"User {user.name} added successfully.", style="green")


def list_users(args):
    data = load_data()

    table = Table(title="Users")
    table.add_column("Name")
    table.add_column("Email")

    for user in data["users"]:
        table.add_row(user["name"], user["email"])

    console.print(table)


def add_project(args):
    data = load_data()

    user = next(
        (item for item in data["users"]
         if item["name"].lower() == args.user.lower()),
        None
    )

    if user is None:
        console.print("User not found.", style="red")
        return

    try:
        datetime.strptime(args.due_date, "%Y-%m-%d")
    except ValueError:
        console.print("Use the date format YYYY-MM-DD.", style="red")
        return

    project = Project(
        args.title,
        args.description,
        args.due_date,
        user["email"]
    )

    data["projects"].append({
        "title": project.title,
        "description": project.description,
        "due_date": project.due_date,
        "user_email": project.user_id
    })

    save_data(data)
    console.print("Project added successfully.", style="green")


def list_projects(args):
    data = load_data()

    table = Table(title="Projects")
    table.add_column("Title")
    table.add_column("Description")
    table.add_column("Due Date")
    table.add_column("User")

    for project in data["projects"]:
        if args.user is None or project["user_email"].lower() == args.user.lower():
            table.add_row(
                project["title"],
                project["description"],
                project["due_date"],
                project["user_email"]
            )

    console.print(table)


def edit_project(args):
    data = load_data()

    project = next(
        (item for item in data["projects"]
         if item["title"].lower() == args.title.lower()),
        None
    )

    if project is None:
        console.print("Project not found.", style="red")
        return

    if args.new_title:
        project["title"] = args.new_title

    if args.description:
        project["description"] = args.description

    if args.due_date:
        try:
            datetime.strptime(args.due_date, "%Y-%m-%d")
        except ValueError:
            console.print("Use the date format YYYY-MM-DD.", style="red")
            return

        project["due_date"] = args.due_date

    save_data(data)
    console.print("Project updated successfully.", style="green")


def add_task(args):
    data = load_data()

    project = next(
        (item for item in data["projects"]
         if item["title"].lower() == args.project.lower()),
        None
    )

    if project is None:
        console.print("Project not found.", style="red")
        return

    contributors = [
        name.strip() for name in args.contributors.split(",") if name.strip()
    ]

    if not contributors:
        console.print("Add at least one contributor.", style="red")
        return

    user_names = [user["name"].lower() for user in data["users"]]

    for name in contributors:
        if name.lower() not in user_names:
            console.print(f"User {name} was not found.", style="red")
            return

    task = Task(args.title, contributors)

    data["tasks"].append({
        "title": task.title,
        "status": task.status,
        "contributors": task.contributors,
        "project_title": project["title"]
    })

    save_data(data)
    console.print("Task added successfully.", style="green")


def list_tasks(args):
    data = load_data()

    table = Table(title="Tasks")
    table.add_column("Title")
    table.add_column("Status")
    table.add_column("Contributors")
    table.add_column("Project")

    for task in data["tasks"]:
        if args.project is None or task["project_title"].lower() == args.project.lower():
            contributors = task.get("contributors", [task.get("assigned_to", "")])
            table.add_row(
                task["title"],
                task["status"],
                ", ".join(contributors),
                task["project_title"]
            )

    console.print(table)


def edit_task(args):
    data = load_data()

    task = next(
        (item for item in data["tasks"]
         if item["title"].lower() == args.title.lower()),
        None
    )

    if task is None:
        console.print("Task not found.", style="red")
        return

    if args.new_title:
        task["title"] = args.new_title

    if args.status:
        task["status"] = args.status

    if args.contributors:
        contributors = [
            name.strip() for name in args.contributors.split(",") if name.strip()
        ]

        user_names = [user["name"].lower() for user in data["users"]]

        if not contributors:
            console.print("Add at least one contributor.", style="red")
            return

        for name in contributors:
            if name.lower() not in user_names:
                console.print(f"User {name} was not found.", style="red")
                return

        task["contributors"] = contributors
        task.pop("assigned_to", None)

    save_data(data)
    console.print("Task updated successfully.", style="green")


def complete_task(args):
    data = load_data()

    task = next(
        (item for item in data["tasks"]
         if item["title"].lower() == args.title.lower()),
        None
    )

    if task is None:
        console.print("Task not found.", style="red")
        return

    task["status"] = "Completed"
    save_data(data)

    console.print("Task completed successfully.", style="green")


def create_parser():
    parser = argparse.ArgumentParser(
        description="Project Management CLI Tool"
    )

    subparsers = parser.add_subparsers(dest="command", required=True)

    user_parser = subparsers.add_parser("add-user", help="Add a new user")
    user_parser.add_argument("--name", required=True)
    user_parser.add_argument("--email", required=True)
    user_parser.set_defaults(func=add_user)

    subparsers.add_parser("list-users", help="List all users").set_defaults(
        func=list_users
    )

    project_parser = subparsers.add_parser("add-project", help="Add a project")
    project_parser.add_argument("--user", required=True)
    project_parser.add_argument("--title", required=True)
    project_parser.add_argument("--description", required=True)
    project_parser.add_argument("--due-date", required=True, dest="due_date")
    project_parser.set_defaults(func=add_project)

    projects_parser = subparsers.add_parser("list-projects", help="List projects")
    projects_parser.add_argument("--user")
    projects_parser.set_defaults(func=list_projects)

    edit_project_parser = subparsers.add_parser("edit-project", help="Edit a project")
    edit_project_parser.add_argument("--title", required=True)
    edit_project_parser.add_argument("--new-title")
    edit_project_parser.add_argument("--description")
    edit_project_parser.add_argument("--due-date")
    edit_project_parser.set_defaults(func=edit_project)

    task_parser = subparsers.add_parser("add-task", help="Add a task")
    task_parser.add_argument("--project", required=True)
    task_parser.add_argument("--title", required=True)
    task_parser.add_argument("--contributors", required=True)
    task_parser.set_defaults(func=add_task)

    tasks_parser = subparsers.add_parser("list-tasks", help="List tasks")
    tasks_parser.add_argument("--project")
    tasks_parser.set_defaults(func=list_tasks)

    edit_task_parser = subparsers.add_parser("edit-task", help="Edit a task")
    edit_task_parser.add_argument("--title", required=True)
    edit_task_parser.add_argument("--new-title")
    edit_task_parser.add_argument("--status", choices=["Pending", "Completed"])
    edit_task_parser.add_argument("--contributors")
    edit_task_parser.set_defaults(func=edit_task)

    complete_parser = subparsers.add_parser("complete-task", help="Complete a task")
    complete_parser.add_argument("--title", required=True)
    complete_parser.set_defaults(func=complete_task)

    return parser


def main():
    parser = create_parser()
    args = parser.parse_args()
    args.func(args)


if __name__ == "__main__":
    main()

