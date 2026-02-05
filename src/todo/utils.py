"""
Utilities module for the todo application.

Contains helper functions for display and other utilities.
"""

from typing import Optional
from .models import Task, TaskStatus


def clear_screen():
    """
    Clear the console screen.
    """
    import os
    os.system('cls' if os.name == 'nt' else 'clear')


def print_task(task: Task):
    """
    Display a single task in a formatted way.
    
    Args:
        task: The Task object to display
    """
    status_icons = {
        TaskStatus.TODO: "☐",
        TaskStatus.IN_PROGRESS: "⏳",
        TaskStatus.COMPLETE: "✓"
    }
    
    icon = status_icons.get(task.status, "?")
    status_text = task.status.value.replace('-', ' ').upper()
    
    print(f"{icon} [{task.id}] {task.title}")
    if task.description:
        print(f"    Description: {task.description}")
    if task.priority:
        print(f"    Priority: {task.priority.capitalize()}")
    if task.due_date:
        print(f"    Due: {task.due_date.strftime('%Y-%m-%d %H:%M')}")
    print(f"    Status: {status_text}")
    print(f"    Created: {task.created_at.strftime('%Y-%m-%d %H:%M')}")


def print_tasks(tasks: list[Task]):
    """
    Display multiple tasks in a formatted table.
    
    Args:
        tasks: List of Task objects to display
    """
    if not tasks:
        print("No tasks found.")
        return
    
    print(f"{'ID':<4} {'Title':<20} {'Status':<12} {'Priority':<10} {'Created':<12}")
    print("-" * 65)
    
    for task in tasks:
        status_text = task.status.value.replace('-', ' ').upper()
        priority_text = task.priority or 'None'
        created_text = task.created_at.strftime('%Y-%m-%d')
        
        print(f"{task.id:<4} {task.title[:19]:<20} {status_text:<12} {priority_text:<10} {created_text:<12}")


def validate_priority(priority: Optional[str]) -> bool:
    """
    Validate that the priority is one of the allowed values.
    
    Args:
        priority: The priority string to validate
        
    Returns:
        True if the priority is valid, False otherwise
    """
    # This is a skeleton implementation - will be completed later
    pass


def format_datetime(dt: Optional[str]) -> Optional[str]:
    """
    Format a datetime string in a consistent way.
    
    Args:
        dt: The datetime string to format
        
    Returns:
        Formatted datetime string or None if input is None
    """
    # This is a skeleton implementation - will be completed later
    pass