from task_utils import add_task, mark_task_as_complete, view_pending_tasks, calculate_progress

def main():
    while True:
        print("\n===== TASK MANAGEMENT SYSTEM =====")
        print("1. Add Task")
        print("2. Mark Task as Complete")
        print("3. View Pending Tasks")
        print("4. View Progress")
        print("5. Exit")
        
        choice = input("Enter your choice (1-5): ").strip()
        
        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            due_date = input("Enter due date (YYYY-MM-DD): ")
            add_task(title, description, due_date)
        
        elif choice == "2":
            if not hasattr(__import__('task_utils'), 'tasks') or len(__import__('task_utils').tasks) == 0:
                print("No tasks available to mark as complete.")
                continue
            print("Tasks:")
            for i, t in enumerate(__import__('task_utils').tasks):
                status = "Completed" if t["completed"] else "Pending"
                print(f"{i}. {t['title']} - {status}")
            index = input("Enter the task index to mark as complete: ")
            if not index.isdigit():
                print("Error: Enter a valid number.")
                continue
            mark_task_as_complete(int(index))
        
        elif choice == "3":
            view_pending_tasks()
        
        elif choice == "4":
            progress = calculate_progress()
            print(f"Progress: {progress:.2f}% tasks completed")
        
        elif choice == "5":
            print("Exiting Task Manager. Goodbye!")
            break
        
        else:
            print("Invalid choice. Please try again.")

if __name__ == "__main__":
    main()