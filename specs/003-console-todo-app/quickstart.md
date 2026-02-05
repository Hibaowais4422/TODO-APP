# Quickstart Guide for Console Todo Application - Phase I

## Prerequisites
- Python 3.13 installed
- UV package manager installed

## Setup
1. Clone or download the project
2. Navigate to the project directory
3. Install dependencies: `uv sync`

## Running the Application
Run the application with the following command:
```
uv run src/main.py
```

## Using the Application
Once the application starts, you'll see a numbered menu:
1. Add Task - Create a new todo item
2. List All Tasks - View all tasks with their status
3. Update Task - Modify an existing task
4. Delete Task - Remove a task from the list
5. Mark as Complete - Change task status (todo, in-progress, complete)
6. Exit - Quit the application

Follow the on-screen prompts to interact with the application.

## Development
To run tests or make modifications:
1. Make your changes to the appropriate files in the `src/todo/` directory
2. Run the application again with `uv run src/main.py` to test your changes

## Project Structure
- `src/main.py` - Application entry point
- `src/todo/models.py` - Task dataclass and TaskStatus enum
- `src/todo/storage.py` - TodoManager class for task management
- `src/todo/cli.py` - Command-line interface functions
- `src/todo/utils.py` - Helper functions