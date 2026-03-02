# task_utils.py
from validation import validate_task_title, validate_task_description, validate_due_date

# Global list of tasks
tasks = []

# Add a task
def add_task(title, description, due_date):
    if not validate_task_title(title):
        return
    if not validate_task_description(description):
        return
    if not validate_due_date(due_date):
        return
    
    task = {
        "title": title,
        "description": description,
        "due_date": due_date,
        "completed": False
    }
    tasks.append(task)
    print("Task added successfully!")

# Mark task as complete by index
def mark_task_as_complete(index):
    if index < 0 or index >= len(tasks):
        print("Error: Invalid task index.")
        return
    tasks[index]["completed"] = True
    print(f"Task '{tasks[index]['title']}' marked as complete!")

# View pending tasks
def view_pending_tasks():
    pending = [t for t in tasks if not t["completed"]]
    if not pending:
        print("No pending tasks.")
        return
    print("\nPending Tasks:")
    for i, task in enumerate(pending):
        print(f"{i}. Title: {task['title']}")
        print(f"   Description: {task['description']}")
        print(f"   Due Date: {task['due_date']}")
        print("-" * 30)

# Calculate progress as percentage
def calculate_progress():
    if not tasks:
        return 0
    completed_count = len([t for t in tasks if t["completed"]])
    progress = (completed_count / len(tasks)) * 100
    return progress