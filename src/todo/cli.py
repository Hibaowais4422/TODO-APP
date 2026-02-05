"""
CLI module for the todo application.

Handles the command-line interface and user interactions.
"""

from typing import Optional
from .storage import TodoManager
from .models import Task, TaskStatus


def display_menu():
    """
    Display the main menu options.
    """
    print("\n" + "="*40)
    print("GIAIC Todo App - Console Edition")
    print("="*40)
    print("1. Add Task")
    print("2. List All Tasks")
    print("3. Update Task")
    print("4. Delete Task")
    print("5. Mark Task Status")
    print("6. Exit")
    print("-"*40)


def get_user_choice() -> int:
    """
    Prompt user for menu selection and return their choice.
    
    Returns:
        The user's menu choice as an integer
    """
    while True:
        try:
            choice = int(input("Enter your choice (1-6): "))
            if 1 <= choice <= 6:
                return choice
            else:
                print("Please enter a number between 1 and 6.")
        except ValueError:
            print("Please enter a valid number.")


def get_task_id() -> int:
    """
    Prompt user for a task ID.
    
    Returns:
        The task ID entered by the user
    """
    while True:
        try:
            task_id = int(input("Enter task ID: "))
            if task_id > 0:
                return task_id
            else:
                print("Please enter a positive number for task ID.")
        except ValueError:
            print("Please enter a valid number for task ID.")


def handle_add_task(todo_manager: TodoManager):
    """
    Handle the task addition flow.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    print("\n--- Add New Task ---")
    title = input("Enter task title: ").strip()
    
    if not title:
        print("Task title cannot be empty!")
        return
    
    description = input("Enter task description (optional): ").strip()
    description = description if description else None
    
    priority_input = input("Enter priority (low/medium/high, optional): ").strip().lower()
    priority = priority_input if priority_input in ['low', 'medium', 'high'] else None
    
    # For simplicity, skipping due date input for now
    due_date = None
    
    try:
        task = todo_manager.add_task(title, description, priority, due_date)
        print(f"\nTask '{task.title}' added successfully with ID {task.id}!")
    except ValueError as e:
        print(f"\nError adding task: {e}")


def handle_list_tasks(todo_manager: TodoManager):
    """
    Display all tasks in a formatted way.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    print("\n--- All Tasks ---")
    tasks = todo_manager.get_all_tasks()
    from .utils import print_tasks  # Import here to avoid circular import
    if not tasks:
        print("No tasks found.")
    else:
        print_tasks(tasks)


def handle_update_task(todo_manager: TodoManager):
    """
    Handle the task update flow.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    print("\n--- Update Task ---")
    task_id = get_task_id()
    
    task = todo_manager.get_task(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    print(f"Updating task: {task.title}")
    
    # Get new values, keeping existing ones if user presses Enter
    new_title = input(f"Enter new title (current: '{task.title}', press Enter to keep): ").strip()
    new_title = new_title if new_title else task.title
    
    new_description = input(f"Enter new description (current: '{task.description or 'None'}', press Enter to keep): ").strip()
    new_description = new_description if new_description else task.description
    
    new_priority = input(f"Enter new priority (current: '{task.priority or 'None'}', press Enter to keep): ").strip().lower()
    new_priority = new_priority if new_priority in ['low', 'medium', 'high'] else task.priority
    
    # For simplicity, skipping due date update for now
    new_due_date = task.due_date
    
    success = todo_manager.update_task(task_id, new_title, new_description, new_priority, new_due_date)
    
    if success:
        print(f"Task {task_id} updated successfully!")
    else:
        print(f"Failed to update task {task_id}.")


def handle_delete_task(todo_manager: TodoManager):
    """
    Handle the task deletion flow.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    print("\n--- Delete Task ---")
    task_id = get_task_id()
    
    task = todo_manager.get_task(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    confirm = input(f"Are you sure you want to delete task '{task.title}'? (y/N): ").lower()
    
    if confirm == 'y':
        success = todo_manager.delete_task(task_id)
        if success:
            print(f"Task {task_id} deleted successfully!")
        else:
            print(f"Failed to delete task {task_id}.")
    else:
        print("Deletion cancelled.")


def handle_mark_task_status(todo_manager: TodoManager):
    """
    Handle the task status update flow.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    print("\n--- Mark Task Status ---")
    task_id = get_task_id()
    
    task = todo_manager.get_task(task_id)
    if not task:
        print(f"No task found with ID {task_id}.")
        return
    
    print(f"Current status of '{task.title}': {task.status.value.replace('-', ' ').upper()}")
    print("Select new status:")
    print("1. Todo")
    print("2. In Progress")
    print("3. Complete")
    
    while True:
        try:
            status_choice = int(input("Enter your choice (1-3): "))
            if status_choice == 1:
                new_status = TaskStatus.TODO
                break
            elif status_choice == 2:
                new_status = TaskStatus.IN_PROGRESS
                break
            elif status_choice == 3:
                new_status = TaskStatus.COMPLETE
                break
            else:
                print("Please enter a number between 1 and 3.")
        except ValueError:
            print("Please enter a valid number.")
    
    success = todo_manager.mark_task_status(task_id, new_status)
    
    if success:
        print(f"Task {task_id} status updated to {new_status.value.replace('-', ' ').upper()}!")
    else:
        print(f"Failed to update status for task {task_id}.")


def run_app(todo_manager: TodoManager):
    """
    Run the main application loop.
    
    Args:
        todo_manager: The TodoManager instance to use
    """
    while True:
        display_menu()
        choice = get_user_choice()
        
        if choice == 1:
            handle_add_task(todo_manager)
        elif choice == 2:
            handle_list_tasks(todo_manager)
        elif choice == 3:
            handle_update_task(todo_manager)
        elif choice == 4:
            handle_delete_task(todo_manager)
        elif choice == 5:
            handle_mark_task_status(todo_manager)
        elif choice == 6:
            print("\nThank you for using GIAIC Todo App!")
            break
        
        # Pause to let user see the result before showing menu again
        input("\nPress Enter to continue...")
        from .utils import clear_screen  # Import here to avoid circular import
        clear_screen()