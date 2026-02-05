# Project Constitution: GIAIC Hackathon II - Phase I - Console Todo App

## Governance
- **RATIFICATION_DATE**: 2026-02-05
- **LAST_AMENDED_DATE**: 2026-02-05
- **CONSTITUTION_VERSION**: 1.0.0

## Core Principles

### 1. Strict Spec-Driven Development
All code must be generated based on approved specifications only. No code shall be written manually without a corresponding specification. Follow the "write spec → get approval → generate code" workflow strictly.

### 2. Technology Stack Compliance
- Use Python 3.13 exclusively
- Package manager: UV
- Dependencies: Standard Library only (no external packages)
- Storage: Strictly in-memory (dict-based, no files, no pickle, no JSON dump)

### 3. Project Layout Requirements
- Project structure: src/ layout (src/main.py + src/todo/ package)
- Code quality: Strict type hints everywhere, dataclasses, clean code, PEP 8, small functions (<30 lines), docstrings

### 4. Import Standards
Zero tolerance for relative imports when running with "uv run src/main.py". Use absolute imports: from todo.storage import TodoManager

### 5. Feature Completeness
Implement all mandatory features:
1. Add task (title required, description optional, priority optional)
2. List all tasks (show id, title, status, priority, created_at)
3. Update task (title, description, priority, due_date)
4. Delete task by ID
5. Mark task complete / in-progress / todo

### 6. Success Criteria
- App runs cleanly with: uv run src/main.py
- No "relative import" or "No pyproject.toml" errors
- Interactive menu works (1=Add, 2=List, 3=Update, 4=Delete, 5=Mark complete, 6=Exit)
- All 5 features work correctly
- Full type hints, clean modular code, no global variables for storage

## Amendment Procedure
Changes to this constitution require explicit approval from the project stakeholders. Version numbers follow semantic versioning:
- MAJOR: Backward incompatible governance/principle removals
- MINOR: New principle/section added
- PATCH: Clarifications, wording, typo fixes