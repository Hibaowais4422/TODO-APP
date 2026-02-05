# Research for Console Todo Application - Phase I

## Decision: Task Status Implementation
**Rationale**: Using an Enum for TaskStatus provides type safety and prevents invalid status values. The three required states (todo, in-progress, complete) map directly to enum values.
**Alternatives considered**: String constants, integers - but Enum provides better type safety and IDE support.

## Decision: In-Memory Storage Approach
**Rationale**: Using a dictionary with integer keys mapping to Task objects provides O(1) lookup time and meets the requirement for in-memory storage. This approach is simple and efficient for the scope of this application.
**Alternatives considered**: Lists, sets - but dictionary provides the required key-value mapping with unique IDs.

## Decision: Dataclass for Task Model
**Rationale**: Dataclasses provide a clean, readable way to define structured data with automatic generation of special methods like __init__, __repr__, etc. Combined with type hints, they offer excellent IDE support and code clarity.
**Alternatives considered**: Regular classes, named tuples - but dataclasses offer the best balance of functionality and simplicity.

## Decision: Absolute Import Strategy
**Rationale**: Using absolute imports (from todo.models import Task) prevents the "attempted relative import" errors and makes dependencies clear. This approach is required by the project constitution.
**Alternatives considered**: Relative imports - but these cause errors when running with uv run src/main.py.

## Decision: CLI Menu Design
**Rationale**: A numbered menu system (1-6) provides a simple, intuitive interface for console applications. This approach is straightforward to implement and easy for users to understand.
**Alternatives considered**: Command-line arguments, natural language parsing - but a menu system is simpler and more appropriate for this type of application.