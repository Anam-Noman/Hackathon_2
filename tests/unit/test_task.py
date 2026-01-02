"""
Unit tests for TodoTask.toggle_status() method.
"""
import pytest
from datetime import datetime
from src.models.task import TodoTask


class TestTodoTaskToggleStatus:
    """Test cases for the toggle_status method in TodoTask class."""
    
    def test_toggle_status_from_incomplete_to_complete(self):
        """Test toggling status from incomplete to complete."""
        task = TodoTask("1", "Test task", "A test task", "incomplete")
        assert task.status == "incomplete"
        
        new_status = task.toggle_status()
        assert new_status == "complete"
        assert task.status == "complete"
    
    def test_toggle_status_from_complete_to_incomplete(self):
        """Test toggling status from complete to incomplete."""
        task = TodoTask("1", "Test task", "A test task", "complete")
        assert task.status == "complete"
        
        new_status = task.toggle_status()
        assert new_status == "incomplete"
        assert task.status == "incomplete"
    
    def test_toggle_status_preserves_other_attributes(self):
        """Test that toggling status preserves other task attributes."""
        original_title = "Test task"
        original_description = "A test task"
        original_id = "1"
        original_created_at = datetime.now()
        
        task = TodoTask(original_id, original_title, original_description, "incomplete", original_created_at)
        
        # Toggle the status
        task.toggle_status()
        
        # Verify other attributes are preserved
        assert task.id == original_id
        assert task.title == original_title
        assert task.description == original_description
        assert task.created_at == original_created_at
    
    def test_multiple_toggles_work_correctly(self):
        """Test that multiple toggles work correctly."""
        task = TodoTask("1", "Test task", "A test task", "incomplete")
        
        # Toggle 1: incomplete -> complete
        status = task.toggle_status()
        assert status == "complete"
        assert task.status == "complete"
        
        # Toggle 2: complete -> incomplete
        status = task.toggle_status()
        assert status == "incomplete"
        assert task.status == "incomplete"
        
        # Toggle 3: incomplete -> complete
        status = task.toggle_status()
        assert status == "complete"
        assert task.status == "complete"