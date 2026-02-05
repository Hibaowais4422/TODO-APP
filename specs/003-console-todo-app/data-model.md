# Data Model for Console Todo Application - Phase I

## Task Entity

### Fields
- **id**: int (unique identifier, auto-generated)
- **title**: str (required task title)
- **description**: str | None (optional task description)
- **status**: TaskStatus (enum with values: TODO, IN_PROGRESS, COMPLETE)
- **created_at**: datetime (timestamp when task was created, auto-generated)
- **due_date**: datetime | None (optional due date)

### Relationships
- The Task entity is managed by the TodoManager class which stores tasks in a dictionary mapping integer IDs to Task objects.

### Validation Rules
- Title must not be empty when creating a new task
- ID must be unique across all tasks
- Status must be one of the predefined TaskStatus enum values

## TaskStatus Enum

### Values
- **TODO**: "todo" - Task is not started
- **IN_PROGRESS**: "in-progress" - Task is currently being worked on
- **COMPLETE**: "complete" - Task has been completed

## TodoManager Entity

### Fields
- **_tasks**: Dict[int, Task] - Dictionary storing all tasks with ID as key
- **_next_id**: int - Counter for generating unique IDs for new tasks

### Methods
- **add_task**(title: str, description: Optional[str] = None, priority: Optional[str] = None, due_date: Optional[datetime] = None) -> Task
- **get_task**(task_id: int) -> Optional[Task]
- **get_all_tasks**() -> List[Task]
- **update_task**(task_id: int, title: Optional[str] = None, description: Optional[str] = None, priority: Optional[str] = None, due_date: Optional[datetime] = None) -> bool
- **delete_task**(task_id: int) -> bool
- **mark_task_status**(task_id: int, status: TaskStatus) -> bool

### State Transitions
Tasks can transition between the three status states (TODO → IN_PROGRESS → COMPLETE) as well as back to previous states if needed.