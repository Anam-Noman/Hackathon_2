"""
Simple test to verify the toggle functionality works.
"""
import sys
import os
sys.path.insert(0, os.path.abspath('.'))

from src.models.task import TodoTask
from src.lib.storage import InMemoryStorage
from src.services.task_service import TaskService


def test_toggle_functionality():
    """Test the basic toggle functionality."""
    print("Testing toggle functionality...")
    
    # Create storage and service
    storage = InMemoryStorage()
    service = TaskService(storage)
    
    # Add a test task
    task = service.add_task("Test task", "This is a test task")
    print(f"Added task: {task.id}, title: {task.title}, status: {task.status}")
    
    # Verify initial status is incomplete
    assert task.status == "incomplete", f"Expected 'incomplete', got '{task.status}'"
    print("PASS: Initial status is 'incomplete'")

    # Toggle the status
    toggled_task = service.toggle_task_status(task.id)
    print(f"Toggled task status: {toggled_task.status}")

    # Verify status changed to complete
    assert toggled_task.status == "complete", f"Expected 'complete', got '{toggled_task.status}'"
    print("PASS: Status toggled to 'complete'")

    # Toggle again
    toggled_task2 = service.toggle_task_status(task.id)
    print(f"Toggled task status again: {toggled_task2.status}")

    # Verify status changed back to incomplete
    assert toggled_task2.status == "incomplete", f"Expected 'incomplete', got '{toggled_task2.status}'"
    print("PASS: Status toggled back to 'incomplete'")

    # Test error handling for non-existent task
    try:
        service.toggle_task_status("non-existent-id")
        print("FAIL: Should have raised an exception for non-existent task")
        return False
    except Exception as e:
        print(f"PASS: Correctly handled non-existent task: {type(e).__name__}")

    print("\nAll tests passed!")
    return True


if __name__ == "__main__":
    success = test_toggle_functionality()
    if success:
        print("\nImplementation is working correctly!")
    else:
        print("\nImplementation has issues!")
        sys.exit(1)