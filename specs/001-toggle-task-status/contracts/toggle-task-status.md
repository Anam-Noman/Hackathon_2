# API Contract: Toggle Task Status

## Endpoint: `todo toggle <task-id>`

### Description
Toggles the completion status of a task between "complete" and "incomplete".

### Request Format
```
todo toggle <task-id>
```

### Parameters
- **task-id** (required): The unique identifier of the task to toggle

### Success Response
- **Status**: Success message indicating the task status was updated
- **Content**: Confirmation message with the new status (e.g., "Task <id> marked as complete")

### Error Responses
- **Task Not Found**: "Error: Task with ID <id> does not exist"
- **Invalid Format**: "Error: Invalid task ID format"
- **Empty List**: "Error: No tasks exist in the list"

### Business Logic
1. Validate that the task ID exists in the in-memory storage
2. If task exists, toggle the status from "incomplete" to "complete" or vice versa
3. Preserve all other task attributes (title, description, timestamp)
4. Return confirmation message with the new status
5. If task doesn't exist, return appropriate error message

### Validation Rules
- Task ID must be a valid identifier that exists in storage
- Operation must not affect any other task attributes
- Operation must be atomic (either fully succeeds or fully fails)