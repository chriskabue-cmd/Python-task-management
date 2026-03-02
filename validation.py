from datetime import datetime

def validate_task_title(title):
    """Ensure task title is not empty."""
    if not title.strip():
        print("Error: Task title cannot be empty.")
        return False
    return True

def validate_task_description(description):
    """Ensure task description is not empty."""
    if not description.strip():
        print("Error: Task description cannot be empty.")
        return False
    return True

def validate_due_date(due_date):
    """Ensure due date is in YYYY-MM-DD format."""
    try:
        datetime.strptime(due_date, "%Y-%m-%d")
        return True
    except ValueError:
        print("Error: Due date must be in YYYY-MM-DD format (YYYY-MM-DD).")
        return False