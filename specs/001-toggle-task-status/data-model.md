# Data Model: Toggle Task Status Feature

## TodoTask Entity

### Attributes
- **id** (string): Unique identifier for the task
  - Validation: Required, non-empty string
- **title** (string): Title of the task
  - Validation: Required, non-empty string
- **description** (string): Optional description of the task
  - Validation: Optional, can be empty
- **status** (string): Current status of the task
  - Values: "incomplete" (default) or "complete"
  - Validation: Must be one of the allowed values
- **created_at** (datetime): Timestamp when the task was created
  - Validation: Required, must be a valid datetime

### Methods
- **toggle_status()**: Switches the status between "complete" and "incomplete"
  - Returns: Updated status value
  - Preserves other attributes unchanged

## Task Storage Model

### In-Memory Dictionary Structure
- **Key**: Task ID (string)
- **Value**: TodoTask object
- **Access Pattern**: O(1) lookup by ID for efficient toggling

### Validation Rules
- Task ID must exist in storage before status toggle operation
- Task attributes must maintain integrity during status toggle
- No persistence outside of application runtime