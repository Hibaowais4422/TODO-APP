# Implementation Plan: Console Todo Application - Phase I

**Branch**: `003-console-todo-app` | **Date**: 2026-02-05 | **Spec**: [link to spec]
**Input**: Feature specification from `/specs/003-console-todo-app/spec.md`

**Note**: This template is filled in by the `/sp.plan` command. See `.specify/templates/commands/plan.md` for the execution workflow.

## Summary

Build a simple, clean, interactive console Todo app using only in-memory storage (dict-based). The application will implement exactly the 5 Basic Level Core Essential features from the official hackathon document with a focus on clean code, proper type hints, and modular architecture.

## Technical Context

**Language/Version**: Python 3.13
**Primary Dependencies**: Standard Library only (no external packages)
**Storage**: In-memory (dict-based, no files, no pickle, no JSON dump)
**Testing**: Manual testing of all 5 features
**Target Platform**: Cross-platform console application
**Project Type**: Single console application
**Performance Goals**: Sub-second response time for all operations
**Constraints**: <30 lines per function, absolute imports only, type hints everywhere
**Scale/Scope**: Single user console application

## Constitution Check

*GATE: Must pass before Phase 0 research. Re-check after Phase 1 design.*

- ✅ Strict Spec-Driven Development: Following approved specification
- ✅ Technology Stack Compliance: Using Python 3.13, UV, Standard Library only
- ✅ Project Layout Requirements: Using src/ layout with proper modules
- ✅ Import Standards: Will use absolute imports only
- ✅ Feature Completeness: Implementing all 5 mandatory features
- ✅ Success Criteria: Will ensure app runs with uv run src/main.py

## Project Structure

### Documentation (this feature)

```text
specs/console-todo-app/
├── plan.md              # This file (/sp.plan command output)
├── research.md          # Phase 0 output (/sp.plan command)
├── data-model.md        # Phase 1 output (/sp.plan command)
├── quickstart.md        # Phase 1 output (/sp.plan command)
├── contracts/           # Phase 1 output (/sp.plan command)
└── tasks.md             # Phase 2 output (/sp.tasks command - NOT created by /sp.plan)
```

### Source Code (repository root)

```text
src/
├── main.py
└── todo/
    ├── __init__.py
    ├── models.py          # Task dataclass + TaskStatus enum
    ├── storage.py         # TodoManager / InMemoryStorage class
    ├── cli.py             # Menu + interactive functions
    └── utils.py           # Helpers (clear_screen, print_task, etc.)
```

**Structure Decision**: Single console application with modular structure following the specification requirements. The src/ layout includes a main.py entry point and a todo package with separate modules for models, storage, CLI, and utilities.

## Complexity Tracking

> **Fill ONLY if Constitution Check has violations that must be justified**

| Violation | Why Needed | Simpler Alternative Rejected Because |
|-----------|------------|-------------------------------------|
| (none)    | (none)     | (none)                              |

## Phase 0: Project Skeleton

- [ ] Create src/todo/__init__.py
- [ ] Create src/todo/models.py with Task dataclass and TaskStatus enum
- [ ] Create src/todo/storage.py with TodoManager class skeleton
- [ ] Create src/todo/cli.py with CLI functions skeleton
- [ ] Create src/todo/utils.py with utility functions
- [ ] Create src/main.py with main function skeleton

## Phase 1: Data Models

- [ ] Implement TaskStatus enum with TODO, IN_PROGRESS, COMPLETE values
- [ ] Implement Task dataclass with id, title, description, status, created_at fields
- [ ] Add proper type hints and default values to Task dataclass
- [ ] Implement __post_init__ to set created_at if not provided

## Phase 2: Storage Layer

- [ ] Create TodoManager class with in-memory storage using dictionary
- [ ] Implement add_task method with auto-generated IDs
- [ ] Implement get_task method to retrieve task by ID
- [ ] Implement get_all_tasks method to return all tasks
- [ ] Implement update_task method to update task properties
- [ ] Implement delete_task method to remove tasks by ID
- [ ] Implement mark_task_status method to update task status
- [ ] Add proper type hints and error handling to all methods

## Phase 3: CLI Layer

- [ ] Implement display_menu function to show numbered options
- [ ] Implement get_user_choice function with input validation
- [ ] Implement handle_add_task function with user prompts
- [ ] Implement handle_list_tasks function to display tasks
- [ ] Implement handle_update_task function with user prompts
- [ ] Implement handle_delete_task function with user prompts
- [ ] Implement handle_mark_task_status function with user prompts
- [ ] Implement run_app function to orchestrate the application
- [ ] Add proper error handling and user feedback

## Phase 4: Entry Point & Main Loop

- [ ] Create main function to initialize TodoManager
- [ ] Implement main loop with menu and user interaction
- [ ] Handle graceful exit when user selects option 6
- [ ] Add proper imports using absolute paths
- [ ] Ensure no relative import errors

## Phase 5: Validation & Testing

- [ ] Verify app runs with `uv run src/main.py`
- [ ] Test Add Task feature works correctly
- [ ] Test List All Tasks feature works correctly
- [ ] Test Update Task feature works correctly
- [ ] Test Delete Task feature works correctly
- [ ] Test Mark Task Complete feature works correctly
- [ ] Confirm no relative import errors
- [ ] Verify all functions have type hints
- [ ] Check code follows PEP 8 style
- [ ] Confirm functions are <30 lines where possible
- [ ] Validate proper docstrings are present
- [ ] Test error handling for invalid inputs