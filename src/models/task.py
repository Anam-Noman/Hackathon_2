"""
TodoTask model with attributes and methods.
"""
from datetime import datetime
from typing import Optional


class TodoTask:
    """
    Represents a single todo item with attributes: 
    unique ID (string), title (string, required), 
    description (string, optional), status (string, default: "incomplete"), 
    timestamp (datetime, creation time)
    """
    
    def __init__(self, 
                 task_id: str, 
                 title: str, 
                 description: Optional[str] = None, 
                 status: str = "incomplete", 
                 created_at: Optional[datetime] = None):
        """
        Initialize a TodoTask instance.
        
        Args:
            task_id: Unique identifier for the task
            title: Title of the task (required)
            description: Optional description of the task
            status: Current status of the task ("incomplete" or "complete")
            created_at: Timestamp when the task was created
        """
        # Allow empty task_id during initialization, validate later
        if task_id is not None and task_id != "" and not isinstance(task_id, str):
            raise ValueError("Task ID must be a string or empty string")
        if not title or not isinstance(title, str):
            raise ValueError("Title must be a non-empty string")
        if status not in ["complete", "incomplete"]:
            raise ValueError("Status must be either 'complete' or 'incomplete'")
        
        self._id = task_id
        self._title = title
        self._description = description or ""
        self._status = status
        self._created_at = created_at or datetime.now()
    
    @property
    def id(self) -> str:
        """Get the task ID."""
        return self._id

    def _set_id(self, task_id: str) -> None:
        """Set the task ID (internal method for storage systems)."""
        if not task_id or not isinstance(task_id, str):
            raise ValueError("Task ID must be a non-empty string")
        self._id = task_id
    
    @property
    def title(self) -> str:
        """Get the task title."""
        return self._title
    
    @title.setter
    def title(self, value: str) -> None:
        """Set the task title."""
        if not value or not isinstance(value, str):
            raise ValueError("Title must be a non-empty string")
        self._title = value
    
    @property
    def description(self) -> str:
        """Get the task description."""
        return self._description
    
    @description.setter
    def description(self, value: str) -> None:
        """Set the task description."""
        self._description = value or ""
    
    @property
    def status(self) -> str:
        """Get the task status."""
        return self._status
    
    @status.setter
    def status(self, value: str) -> None:
        """Set the task status."""
        if value not in ["complete", "incomplete"]:
            raise ValueError("Status must be either 'complete' or 'incomplete'")
        self._status = value
    
    @property
    def created_at(self) -> datetime:
        """Get the task creation timestamp."""
        return self._created_at
    
    def toggle_status(self) -> str:
        """
        Switches the status between "complete" and "incomplete".
        
        Returns:
            Updated status value
        """
        if self._status == "complete":
            self._status = "incomplete"
        else:
            self._status = "complete"
        return self._status
    
    def to_dict(self) -> dict:
        """Convert the task to a dictionary representation."""
        return {
            "id": self._id,
            "title": self._title,
            "description": self._description,
            "status": self._status,
            "created_at": self._created_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict) -> 'TodoTask':
        """Create a TodoTask instance from a dictionary."""
        return cls(
            task_id=data["id"],
            title=data["title"],
            description=data.get("description"),
            status=data.get("status", "incomplete"),
            created_at=datetime.fromisoformat(data["created_at"]) if data.get("created_at") else None
        )
    
    def __repr__(self) -> str:
        """String representation of the task."""
        return f"TodoTask(id='{self._id}', title='{self._title}', status='{self._status}')"
    
    def __eq__(self, other) -> bool:
        """Check equality with another task."""
        if not isinstance(other, TodoTask):
            return False
        return (self._id == other._id and 
                self._title == other._title and 
                self._description == other._description and 
                self._status == other._status)