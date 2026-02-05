# Feature Specification: Console Todo Application - Phase I

**Feature Branch**: `003-console-todo-app`
**Created**: 2026-02-05
**Status**: Draft
**Input**: User description: "Phase I: In-Memory Python Console Todo Application – GIAIC Hackathon II Target audience: Qwen acting as Senior AI Architect & code generator (following strict Spec-Driven Development rules from Panaversity Hackathon II) Focus: - Build a simple, clean, interactive console Todo app using only in-memory storage (dict-based) - Implement exactly the 5 Basic Level Core Essential features from the official hackathon document: 1. Add Task – Create new todo item 2. Delete Task – Remove task from list 3. Update Task – Modify existing task details 4. View Task List – Display all tasks 5. Mark as Complete – Toggle task completion status - Use modular src/ package layout with strict type hints, dataclasses, clean code - Ensure the app runs error-free with absolute imports and command: uv run src/main.py Success criteria: - App starts and shows numbered menu without any import errors - Menu options work correctly: 1 = Add Task 2 = View/List all Tasks 3 = Update Task 4 = Delete Task 5 = Mark as Complete 6 = Exit - All 5 features fully functional and tested - Strictly in-memory only (data lost when program exits) - Full type hints on all functions/methods (from typing import ..., from __future__ import annotations) - Code follows PEP 8, functions short, meaningful names, docstrings - Absolute imports only (e.g. from todo.models import Task, from todo.storage import TodoManager) - No relative imports (.storage etc.) to prevent "attempted relative import" error - No external packages – standard library only - Project structure matches the one you just created Constraints: - Python 3.13 only - UV package manager - No persistent storage (no file, JSON, pickle, DB) - No advanced features (no priority, tags, search, filter, sort, due date, recurring, reminders) - No web UI, chatbot, FastAPI, Next.js, Docker, Kubernetes (these are Phase II+) - No manual coding – code generated only after spec approval - Follow CONSTITUTION.md strictly Not building in Phase I: - Any intermediate or advanced features from the hackathon doc - File saving or database - AI chatbot, voice, multi-language - Deployment Please generate a complete detailed specification document named 02-detailed-specification.md that includes: - Project overview & Phase I objective (copy exact text from hackathon doc) - User stories for exactly the 5 basic features - CLI menu design (numbered options, input prompts, output format) - Task model definition (dataclass with fields: id: int, title: str, description: str | None, status: str = "todo" or Enum, created_at: datetime) - In-memory storage design (TodoManager class with dict[int, Task]) - Input validation & error handling (empty title, invalid ID, non-numeric input) - Example input/output for each menu option - Acceptance criteria for each feature - Run instructions: uv sync → uv run src/main.py - ASCII project structure diagram Paste the full Markdown content of 02-detailed-specification.md here."

## Project Overview & Phase I Objective

Build a simple, clean, interactive console Todo app using only in-memory storage (dict-based). The application will implement exactly the 5 Basic Level Core Essential features from the official hackathon document with a focus on clean code, proper type hints, and modular architecture.

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Add Task (Priority: P1)

As a user, I want to add new tasks to my todo list so that I can keep track of things I need to do.

**Why this priority**: This is the foundational feature that enables all other functionality. Without the ability to add tasks, the application has no value.

**Independent Test**: The application can be tested by adding a new task with a title and verifying it appears in the task list.

**Acceptance Scenarios**:

1. **Given** I am at the main menu, **When** I select "Add Task" and enter a valid title, **Then** the task is added to the list with a unique ID and creation timestamp
2. **Given** I am adding a task, **When** I enter an empty title, **Then** I receive an error message and the task is not added

---

### User Story 2 - View Task List (Priority: P1)

As a user, I want to view all my tasks so that I can see what I need to do.

**Why this priority**: This is essential for users to see their tasks and is required to verify other operations.

**Independent Test**: The application can be tested by adding tasks and then viewing the complete list to verify they appear correctly.

**Acceptance Scenarios**:

1. **Given** I have added tasks to my list, **When** I select "View Task List", **Then** all tasks are displayed with their ID, title, status, and creation date
2. **Given** I have no tasks in my list, **When** I select "View Task List", **Then** I see a message indicating there are no tasks

---

### User Story 3 - Update Task (Priority: P2)

As a user, I want to update my existing tasks so that I can modify details as needed.

**Why this priority**: This allows users to refine their tasks after creation, improving the application's utility.

**Independent Test**: The application can be tested by updating a task's details and verifying the changes are reflected in the task list.

**Acceptance Scenarios**:

1. **Given** I have tasks in my list, **When** I select "Update Task" and enter a valid task ID with new details, **Then** the task is updated with the new information
2. **Given** I attempt to update a non-existent task, **When** I enter an invalid task ID, **Then** I receive an error message and no changes are made

---

### User Story 4 - Delete Task (Priority: P2)

As a user, I want to delete tasks that I no longer need so that my list stays organized.

**Why this priority**: This allows users to remove completed or irrelevant tasks, maintaining a clean list.

**Independent Test**: The application can be tested by deleting a task and verifying it no longer appears in the task list.

**Acceptance Scenarios**:

1. **Given** I have tasks in my list, **When** I select "Delete Task" and enter a valid task ID, **Then** the task is removed from the list
2. **Given** I attempt to delete a non-existent task, **When** I enter an invalid task ID, **Then** I receive an error message and no changes are made

---

### User Story 5 - Mark Task Complete (Priority: P1)

As a user, I want to mark tasks as complete so that I can track my progress.

**Why this priority**: This is a core functionality that allows users to track task completion status, which is fundamental to a todo application.

**Independent Test**: The application can be tested by marking a task as complete and verifying the status change is reflected in the task list.

**Acceptance Scenarios**:

1. **Given** I have tasks in my list, **When** I select "Mark as Complete" and enter a valid task ID, **Then** the task status is updated to "Complete"
2. **Given** I attempt to mark a non-existent task as complete, **When** I enter an invalid task ID, **Then** I receive an error message and no changes are made

---

### Edge Cases

- What happens when the user enters non-numeric input for task ID?
- How does the system handle very long task titles or descriptions?
- What happens when the user enters invalid menu choices?
- How does the system handle empty input for required fields?

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a numbered menu interface with options: 1=Add Task, 2=View/List all Tasks, 3=Update Task, 4=Delete Task, 5=Mark as Complete, 6=Exit
- **FR-002**: System MUST allow users to add tasks with a required title and optional description
- **FR-003**: System MUST store tasks in memory using a dictionary with integer keys
- **FR-004**: System MUST assign a unique sequential ID to each new task
- **FR-005**: System MUST display all tasks with their ID, title, status, and creation timestamp
- **FR-006**: System MUST allow users to update task details (title, description) by ID
- **FR-007**: System MUST allow users to delete tasks by ID
- **FR-008**: System MUST allow users to change task status (todo, in-progress, complete) by ID
- **FR-009**: System MUST validate user input and provide appropriate error messages
- **FR-010**: System MUST handle invalid task IDs gracefully without crashing
- **FR-011**: System MUST prevent adding tasks with empty titles
- **FR-012**: System MUST record the creation timestamp for each task
- **FR-013**: System MUST run without errors using the command: `uv run src/main.py`

### Key Entities

- **Task**: Represents a single todo item with attributes: id (int), title (str), description (str | None), status (Enum: todo/in-progress/complete), created_at (datetime)
- **TodoManager**: Manages in-memory storage of tasks using a dictionary mapping integer IDs to Task objects

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: Application starts without import errors and displays the main menu when running `uv run src/main.py`
- **SC-002**: All 5 menu options (Add, View, Update, Delete, Mark Complete) function correctly without crashes
- **SC-003**: Users can successfully add, view, update, delete, and mark tasks as complete
- **SC-004**: All functions have complete type hints and follow PEP 8 style guidelines
- **SC-005**: The application uses absolute imports only and runs without "attempted relative import" errors
- **SC-006**: Data is stored in-memory only and is lost when the program exits
- **SC-007**: All functions are less than 30 lines and include appropriate docstrings
- **SC-008**: The application handles invalid inputs gracefully with appropriate error messages

## CLI Menu Design

The application will present a numbered menu system:
1. Add Task - Prompts for task title and optional description
2. View/List all Tasks - Displays all tasks in a tabular format
3. Update Task - Prompts for task ID and new details
4. Delete Task - Prompts for task ID to delete
5. Mark as Complete - Prompts for task ID and new status
6. Exit - Exits the application

## Task Model Definition

The Task entity will be implemented as a dataclass with the following fields:
- id: int (unique identifier)
- title: str (required task title)
- description: str | None (optional task description)
- status: TaskStatus (enum with values: todo, in-progress, complete)
- created_at: datetime (timestamp when task was created)

## In-Memory Storage Design

The TodoManager class will manage tasks using a dictionary with integer keys mapping to Task objects:
- `_tasks: Dict[int, Task]` - stores all tasks
- `_next_id: int` - tracks the next available ID for new tasks
- Methods for CRUD operations: add_task, get_task, get_all_tasks, update_task, delete_task, mark_task_status

## Input Validation & Error Handling

- Empty title validation: Prevents adding tasks with empty titles
- Invalid ID validation: Checks if task exists before update/delete operations
- Non-numeric input validation: Handles non-numeric input for task IDs gracefully
- Menu choice validation: Ensures user enters valid menu options

## Example Input/Output for Each Menu Option

1. Add Task:
   - Input: "Buy groceries" (title), "Milk, bread, eggs" (description)
   - Output: "Task 'Buy groceries' added successfully with ID 1!"

2. View Task List:
   - Input: None required
   - Output: Tabular display of all tasks with ID, Title, Status, Priority, Created date

3. Update Task:
   - Input: Task ID (1), new title ("Buy food")
   - Output: "Task 1 updated successfully!"

4. Delete Task:
   - Input: Task ID (1)
   - Output: "Task 1 deleted successfully!"

5. Mark as Complete:
   - Input: Task ID (1), status selection (3 for Complete)
   - Output: "Task 1 status updated to COMPLETE!"

## Run Instructions

1. Install dependencies: `uv sync`
2. Run the application: `uv run src/main.py`

## ASCII Project Structure Diagram

```
giaic-todo-phase1/
├── CONSTITUTION.md
├── QWEN.md
├── pyproject.toml
├── README.md
├── specs/
│   ├── 01-requirements.md
│   ├── 02-detailed-specification.md
│   └── tasks.md
└── src/
    ├── main.py
    └── todo/
        ├── __init__.py
        ├── models.py          # Task dataclass + TaskStatus enum
        ├── storage.py         # TodoManager / InMemoryStorage class
        ├── cli.py             # Menu + interactive functions
        └── utils.py           # Helpers (clear_screen, print_task, etc.)
```