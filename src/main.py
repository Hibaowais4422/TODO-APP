"""
Main entry point for the GIAIC Hackathon II - Phase I - Console Todo App.

This module initializes the application and handles the main execution flow.
"""

from todo.storage import TodoManager
from todo.cli import run_app


def main():
    """
    Main function to run the todo application.
    
    Initializes the TodoManager and starts the CLI application.
    """
    todo_manager = TodoManager()
    run_app(todo_manager)


if __name__ == "__main__":
    main()