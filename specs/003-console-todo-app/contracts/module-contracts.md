# Module Interface Contracts for Console Todo Application

## TodoManager Interface

### Methods

#### add_task(title: str, description: Optional[str] = None, priority: Optional[str] = None, due_date: Optional[datetime] = None) -> Task
- **Purpose**: Add a new task to the in-memory storage
- **Preconditions**: 
  - title must not be empty
- **Postconditions**:
  - New Task object is created with unique ID
  - Task is stored in the internal dictionary
  - Returns the newly created Task object
- **Errors**: 
  - Raises ValueError if title is empty

#### get_task(task_id: int) -> Optional[Task]
- **Purpose**: Retrieve a task by its ID
- **Preconditions**: 
  - task_id must be a positive integer
- **Postconditions**:
  - Returns Task object if found
  - Returns None if task doesn't exist
- **Errors**: None

#### get_all_tasks() -> List[Task]
- **Purpose**: Retrieve all tasks
- **Preconditions**: None
- **Postconditions**:
  - Returns a list of all Task objects
  - Returns empty list if no tasks exist
- **Errors**: None

#### update_task(task_id: int, title: Optional[str] = None, description: Optional[str] = None, priority: Optional[str] = None, due_date: Optional[datetime] = None) -> bool
- **Purpose**: Update an existing task's properties
- **Preconditions**: 
  - task_id must exist in storage
- **Postconditions**:
  - Returns True if update was successful
  - Returns False if task doesn't exist
  - Only specified properties are updated
- **Errors**: None

#### delete_task(task_id: int) -> bool
- **Purpose**: Remove a task from storage
- **Preconditions**: 
  - task_id must exist in storage
- **Postconditions**:
  - Returns True if deletion was successful
  - Returns False if task doesn't exist
  - Task is removed from storage
- **Errors**: None

#### mark_task_status(task_id: int, status: TaskStatus) -> bool
- **Purpose**: Update the status of a task
- **Preconditions**: 
  - task_id must exist in storage
  - status must be a valid TaskStatus enum value
- **Postconditions**:
  - Returns True if status update was successful
  - Returns False if task doesn't exist
  - Task status is updated to the new value
- **Errors**: None

## CLI Interface

### Functions

#### display_menu()
- **Purpose**: Show the main menu options to the user
- **Preconditions**: None
- **Postconditions**: Menu is displayed to the user
- **Errors**: None

#### get_user_choice() -> int
- **Purpose**: Get and validate the user's menu selection
- **Preconditions**: None
- **Postconditions**: Returns a valid menu choice (1-6)
- **Errors**: Continues prompting until valid input is received

#### handle_add_task(todo_manager: TodoManager)
- **Purpose**: Handle the task addition workflow
- **Preconditions**: 
  - todo_manager must be initialized
- **Postconditions**:
  - New task is added to storage if input is valid
  - User receives appropriate feedback
- **Errors**: Handles invalid input gracefully

#### handle_list_tasks(todo_manager: TodoManager)
- **Purpose**: Display all tasks to the user
- **Preconditions**: 
  - todo_manager must be initialized
- **Postconditions**:
  - All tasks are displayed in a formatted way
- **Errors**: None

#### handle_update_task(todo_manager: TodoManager)
- **Purpose**: Handle the task update workflow
- **Preconditions**: 
  - todo_manager must be initialized
- **Postconditions**:
  - Task is updated if input is valid
  - User receives appropriate feedback
- **Errors**: Handles invalid input gracefully

#### handle_delete_task(todo_manager: TodoManager)
- **Purpose**: Handle the task deletion workflow
- **Preconditions**: 
  - todo_manager must be initialized
- **Postconditions**:
  - Task is deleted if input is valid
  - User receives appropriate feedback
- **Errors**: Handles invalid input gracefully

#### handle_mark_task_status(todo_manager: TodoManager)
- **Purpose**: Handle the task status update workflow
- **Preconditions**: 
  - todo_manager must be initialized
- **Postconditions**:
  - Task status is updated if input is valid
  - User receives appropriate feedback
- **Errors**: Handles invalid input gracefully