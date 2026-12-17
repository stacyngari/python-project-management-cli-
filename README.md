
# Python Project Management CLI Tool

A simple command-line application for managing users, projects, and tasks using Python.

## Features

- Add and list users.
- Create and view projects.
- Assign projects to users.
- Add tasks to projects.
- Assign multiple contributors to tasks.
- Update project details.
- Update task details and status.
- Mark tasks as completed.
- Save information using JSON files.
- Display information in formatted tables using Rich.

## Technologies Used

- Python
- Object-Oriented Programming
- Argparse
- JSON
- Rich
- Pytest
- Pipenv

## Project Structure

```text
python-project-management-cli/
├── main.py
├── models/
│   ├── person.py
│   ├── user.py
│   ├── project.py
│   └── task.py
├── utils/
│   └── storage.py
├── data/
│   └── data.json
├── tests/
│   ├── test_models.py
│   └── test_storage.py
├── Pipfile
├── Pipfile.lock
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/stacyngari/python-project-management-cli-.git
```

Move into the project directory:

```bash
cd python-project-management-cli
```

Install dependencies:

```bash
pipenv install --dev
```

Activate the virtual environment:

```bash
pipenv shell
```

## Usage

Run the application using:

```bash
python main.py --help
```

### Add a user

```bash
python main.py add-user --name "Alex" --email "alex@gmail.com"
```

### List users

```bash
python main.py list-users
```

### Add a project

```bash
python main.py add-project --user "Alex" --title "Portfolio Website" --description "Build a portfolio website" --due-date "2027-01-20"
```

### List projects

```bash
python main.py list-projects
```

### Edit a project

```bash
python main.py edit-project --title "Portfolio Website" --description "Build and launch a portfolio website"
```

### Add a task

```bash
python main.py add-task --project "Portfolio Website" --title "Design homepage" --contributors "Alex, Sarah"
```

### List tasks

```bash
python main.py list-tasks
```

### Edit a task

```bash
python main.py edit-task --title "Design homepage" --status "Completed"
```

### Complete a task

```bash
python main.py complete-task --title "Design homepage"
```

## Running Tests

Run the test suite:

```bash
pipenv run pytest -v
```

## Data Storage

The application stores users, projects, and tasks in `data/data.json`. Information is saved automatically when changes are made.

## Known Limitations

- Data is stored locally in a JSON file.
- The application does not have a graphical interface.
- Users are identified by their email addresses, while task contributors are identified by their names.
