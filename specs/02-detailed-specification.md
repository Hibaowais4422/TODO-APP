# Detailed Specification: GIAIC Hackathon II - Phase I - Console Todo App

## System Architecture

### Components Overview
The application consists of five main modules:
1. `models.py` - Defines data structures and enumerations
2. `storage.py` - Manages in-memory task storage and operations
3. `cli.py` - Handles user interface and menu navigation
4. `utils.py` - Contains utility functions for display and helpers
5. `main.py` - Entry point and application orchestrator

## Data Models

### Task Dataclass
```python
from dataclasses import dataclass
from datetime import datetime
from enum import Enum
from typing import Optional

class TaskStatus(Enum):
    TODO = "todo"
    IN_PROGRESS = "in-progress"
    COMPLETE = "complete"

@dataclass
class Task:
    id: int
    title: str
    description: Optional[str] = None
    priority: Optional[str] = None  # "low", "medium", "high"
    status: TaskStatus = TaskStatus.TODO
    created_at: datetime = None
    due_date: Optional[datetime] = None
    
    def __post_init__(self):
        if self.created_at is None:
            self.created_at = datetime.now()
```

## Storage Layer

### TodoManager Class
The `TodoManager` class manages all task operations:

```python
from typing import Dict, List, Optional
from .models import Task, TaskStatus

class TodoManager:
    def __init__(self):
        self._tasks: Dict[int, Task] = {}
        self._next_id: int = 1
    
    def add_task(self, title: str, description: Optional[str] = None, 
                 priority: Optional[str] = None, due_date: Optional[datetime] = None) -> Task:
        """Add a new task and return the created Task object."""
        pass
    
    def get_task(self, task_id: int) -> Optional[Task]:
        """Retrieve a task by its ID."""
        pass
    
    def get_all_tasks(self) -> List[Task]:
        """Return all tasks."""
        pass
    
    def update_task(self, task_id: int, title: Optional[str] = None, 
                    description: Optional[str] = None, priority: Optional[str] = None,
                    due_date: Optional[datetime] = None) -> bool:
        """Update an existing task. Returns True if successful."""
        pass
    
    def delete_task(self, task_id: int) -> bool:
        """Delete a task by its ID. Returns True if successful."""
        pass
    
    def mark_task_status(self, task_id: int, status: TaskStatus) -> bool:
        """Update the status of a task. Returns True if successful."""
        pass
```

## User Interface

### Menu System
The application presents a numbered menu system:
1. Add Task
2. List All Tasks
3. Update Task
4. Delete Task
5. Mark Task Complete/In Progress
6. Exit

### CLI Module Functions
```python
def display_menu():
    """Display the main menu options."""
    pass

def get_user_choice() -> int:
    """Prompt user for menu selection and return their choice."""
    pass

def handle_add_task(todo_manager: TodoManager):
    """Handle the task addition flow."""
    pass

def handle_list_tasks(todo_manager: TodoManager):
    """Display all tasks in a formatted way."""
    pass

def handle_update_task(todo_manager: TodoManager):
    """Handle the task update flow."""
    pass

def handle_delete_task(todo_manager: TodoManager):
    """Handle the task deletion flow."""
    pass

def handle_mark_task_status(todo_manager: TodoManager):
    """Handle the task status update flow."""
    pass
```

## Implementation Details

### Main Application Flow
1. Initialize TodoManager
2. Enter loop showing menu and processing user selections
3. Exit when user selects option 6

### Error Handling
- Validate user inputs appropriately
- Handle invalid task IDs gracefully
- Provide clear error messages for failed operations

### Type Safety
- All functions must have complete type annotations
- Use Optional for nullable values
- Use Union types where appropriate
- Leverage dataclasses for structured data

## Testing Considerations
- Each function should be testable in isolation
- Storage operations should be mockable
- CLI functions should accept dependencies as parameters