"""
Custom exception classes for task operations.
"""


class TaskException(Exception):
    """Base exception class for task-related errors."""
    pass


class TaskNotFoundError(TaskException):
    """Raised when a task with the specified ID is not found."""
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Task with ID '{task_id}' not found")


class InvalidTaskIdError(TaskException):
    """Raised when an invalid task ID is provided."""
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Invalid task ID format: '{task_id}'")


class EmptyTaskListError(TaskException):
    """Raised when attempting to perform an operation on an empty task list."""
    def __init__(self):
        super().__init__("No tasks exist in the list")


class TaskValidationError(TaskException):
    """Raised when a task fails validation."""
    pass


class DuplicateTaskIdError(TaskException):
    """Raised when attempting to create a task with an ID that already exists."""
    def __init__(self, task_id: str):
        self.task_id = task_id
        super().__init__(f"Task with ID '{task_id}' already exists")