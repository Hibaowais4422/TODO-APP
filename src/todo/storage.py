"""
Storage module for the todo application.

Contains the TodoManager class for managing tasks in memory.
"""

from typing import Dict, List, Optional
from .models import Task, TaskStatus
from datetime import datetime


class TodoManager:
    """
    Manages tasks in memory using a dictionary-based storage system.
    
    This class handles all CRUD operations for tasks and maintains
    the in-memory storage of tasks.
    """
    
    def __init__(self):
        """
        Initialize the TodoManager with an empty task dictionary
        and set the initial ID counter.
        """
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = None, 
                 priority: Optional[str] = None, due_date: Optional[datetime] = None) -> Task:
        """
        Add a new task and return the created Task object.
        
        Args:
            title: The title of the task (required)
            description: Optional description of the task
            priority: Optional priority level (e.g., 'low', 'medium', 'high')
            due_date: Optional due date for the task
            
        Returns:
            The newly created Task object
        """
        if not title.strip():
            raise ValueError("Task title cannot be empty")
        
        # Validate length of title and description
        if len(title) > 100:  # Max 100 characters for title
            raise ValueError("Task title cannot exceed 100 characters")
        
        if description and len(description) > 500:  # Max 500 characters for description
            raise ValueError("Task description cannot exceed 500 characters")
        
        task = Task(
            id=self._next_id,
            title=title,
            description=description,
            priority=priority,
            due_date=due_date
        )
        self._tasks[self._next_id] = task
        self._next_id += 1
        return task
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """
        Retrieve a task by its ID.
        
        Args:
            task_id: The ID of the task to retrieve
            
        Returns:
            The Task object if found, None otherwise
        """
        return self._tasks.get(task_id)
    
    def get_all_tasks(self) -> List[Task]:
        """
        Return all tasks.
        
        Returns:
            A list of all Task objects
        """
        return list(self._tasks.values())
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None, priority: Optional[str] = None,
                    due_date: Optional[datetime] = None) -> bool:
        """
        Update an existing task.
        
        Args:
            task_id: The ID of the task to update
            title: New title (optional)
            description: New description (optional)
            priority: New priority (optional)
            due_date: New due date (optional)
            
        Returns:
            True if the task was updated successfully, False otherwise
        """
        if task_id not in self._tasks:
            return False
        
        task = self._tasks[task_id]
        
        if title is not None:
            task.title = title
        if description is not None:
            task.description = description
        if priority is not None:
            task.priority = priority
        if due_date is not None:
            task.due_date = due_date
            
        return True
    
    def delete_task(self, task_id: int) -> bool:
        """
        Delete a task by its ID.
        
        Args:
            task_id: The ID of the task to delete
            
        Returns:
            True if the task was deleted successfully, False otherwise
        """
        if task_id not in self._tasks:
            return False
        
        del self._tasks[task_id]
        return True
    
    def mark_task_status(self, task_id: int, status: TaskStatus) -> bool:
        """
        Update the status of a task.
        
        Args:
            task_id: The ID of the task to update
            status: The new status for the task
            
        Returns:
            True if the task status was updated successfully, False otherwise
        """
        if task_id not in self._tasks:
            return False
        
        self._tasks[task_id].status = status
        return True