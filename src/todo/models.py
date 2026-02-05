"""
Models module for the todo application.

Contains dataclasses and enums for representing tasks.
"""

from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional


class TaskStatus(Enum):
    """
    Enum representing the possible statuses of a task.
    """
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    COMPLETE = "complete"


@dataclass
class Task:
    """
    Dataclass representing a task in the todo application.
    
    Attributes:
        id: Unique identifier for the task
        title: Title of the task (required)
        description: Optional description of the task
        priority: Optional priority level (e.g., 'low', 'medium', 'high')
        status: Current status of the task (defaults to TODO)
        created_at: Timestamp when the task was created
        due_date: Optional due date for the task
    """
    id: int
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None
    status: TaskStatus = TaskStatus.TODO
    created_at: datetime = None
    due_date: Optional[datetime] = None

    def __post_init__(self):
        """
        Set the created_at timestamp if not already set.
        """
        if self.created_at is None:
            self.created_at = datetime.now()