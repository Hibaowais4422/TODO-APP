# Requirements Document: GIAIC Hackathon II - Phase I - Console Todo App

## Project Overview
This document outlines the requirements for a console-based todo application with in-memory storage. The application will allow users to manage their tasks through an interactive menu system.

## Functional Requirements

### 1. Add Task
- Users must be able to add a new task with a required title
- Description and priority should be optional fields
- Each task must be assigned a unique ID upon creation
- Created timestamp should be automatically recorded

### 2. List Tasks
- Display all tasks with their ID, title, status, priority, and creation date
- Tasks should be displayed in a readable format
- Different status indicators should be clearly visible (todo, in-progress, complete)

### 3. Update Task
- Users must be able to update task details (title, description, priority, due date)
- System should validate that the task ID exists before allowing updates
- Updates should preserve the original creation timestamp

### 4. Delete Task
- Users must be able to delete a task by its ID
- System should confirm deletion before removing the task
- Deleted tasks should be permanently removed

### 5. Mark Task Status
- Users must be able to change a task's status to one of the following:
  - Todo (not started)
  - In Progress
  - Complete
- Status changes should be validated and recorded with timestamps

## Technical Requirements

### Platform & Language
- Application must run on Python 3.13
- Use only standard library modules (no external dependencies)
- Application entry point: `uv run src/main.py`

### Architecture
- Implement in-memory storage using Python dictionaries
- No file-based persistence (no pickle, JSON, or other serialization)
- Use object-oriented design with clear separation of concerns
- Implement proper data models using dataclasses
- Apply clean code principles with small functions (<30 lines)

### Code Quality
- Full type hinting required throughout the codebase
- Include docstrings for all public functions and classes
- Follow PEP 8 style guidelines
- Use absolute imports (avoid relative imports)

## Non-functional Requirements

### Usability
- Provide a clear, intuitive console-based menu system
- Display meaningful error messages for invalid inputs
- Allow users to navigate between different operations easily

### Performance
- Application should respond to user input within 1 second
- In-memory operations should be near instantaneous

### Maintainability
- Modular code organization with clear responsibilities
- Separate concerns into different modules (models, storage, CLI, utilities)