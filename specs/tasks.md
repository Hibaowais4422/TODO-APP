# Tasks Checklist: GIAIC Hackathon II - Phase I - Console Todo App

## Project Setup
- [x] Create CONSTITUTION.md with project principles
- [x] Create QWEN.md with project context
- [x] Create pyproject.toml with project metadata
- [x] Create specs folder structure
- [x] Create 01-requirements.md
- [x] Create 02-detailed-specification.md
- [ ] Create tasks.md (this file)

## Implementation Tasks

### Models Module (`src/todo/models.py`)
- [ ] Define TaskStatus enum with TODO, IN_PROGRESS, COMPLETE values
- [ ] Create Task dataclass with id, title, description, priority, status, created_at, due_date
- [ ] Add proper type hints and default values
- [ ] Implement __post_init__ to set created_at if not provided

### Storage Module (`src/todo/storage.py`)
- [ ] Create TodoManager class
- [ ] Implement in-memory storage using dictionary
- [ ] Add method to add tasks with auto-generated IDs
- [ ] Add method to get a single task by ID
- [ ] Add method to get all tasks
- [ ] Add method to update task properties
- [ ] Add method to delete tasks by ID
- [ ] Add method to mark task status
- [ ] Include proper type hints and error handling

### Utilities Module (`src/todo/utils.py`)
- [ ] Create clear_screen function to clear console
- [ ] Create print_task function to display individual tasks nicely
- [ ] Create print_tasks function to display multiple tasks in table format
- [ ] Add helper functions for input validation

### CLI Module (`src/todo/cli.py`)
- [ ] Implement display_menu function
- [ ] Implement get_user_choice function with validation
- [ ] Implement handle_add_task function with user prompts
- [ ] Implement handle_list_tasks function
- [ ] Implement handle_update_task function
- [ ] Implement handle_delete_task function
- [ ] Implement handle_mark_task_status function
- [ ] Add proper error handling and user feedback

### Main Module (`src/main.py`)
- [ ] Create main function to orchestrate the application
- [ ] Initialize TodoManager
- [ ] Implement main loop with menu and user interaction
- [ ] Handle graceful exit
- [ ] Add proper imports using absolute paths

## Verification Tasks
- [ ] Verify app runs with `uv run src/main.py`
- [ ] Test all 5 required features work correctly
- [ ] Confirm no relative import errors
- [ ] Verify all functions have type hints
- [ ] Check code follows PEP 8 style
- [ ] Confirm functions are <30 lines where possible
- [ ] Validate proper docstrings are present