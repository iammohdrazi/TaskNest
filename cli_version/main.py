from db.database import init_db
from services import task_service
from utils import reports

def menu():
    print("\nSmart Task Manager")
    print("1. Add Task")
    print("2. View Tasks")
    print("3. Mark Task Completed")
    print("4. Delete Task")
    print("5. Export Tasks to CSV")
    print("6. Show Summary")
    print("7. Exit")

if __name__ == "__main__":
    init_db()

    while True:
        menu()
        choice = input("Choose an option: ")

        if choice == "1":
            title = input("Enter task title: ")
            description = input("Enter task description: ")
            deadline = input("Enter deadline (YYYY-MM-DD): ")
            priority = input("Priority (Low/Medium/High): ")
            tags = input("Enter tags (comma separated): ")
            print(task_service.create_task(title, description, deadline, priority, tags))

        elif choice == "2":
            tasks = task_service.list_tasks()
            for t in tasks:
                print(f"ID:{t[0]} | Title:{t[1]} | Deadline:{t[3]} | Priority:{t[4]} | Tags:{t[5]} | Status:{t[6]}")

        elif choice == "3":
            task_id = int(input("Enter task ID to mark completed: "))
            print(task_service.mark_task_done(task_id))

        elif choice == "4":
            task_id = int(input("Enter task ID to delete: "))
            print(task_service.remove_task(task_id))

        elif choice == "5":
            print(reports.export_tasks_to_csv())

        elif choice == "6":
            summary = reports.task_summary()
            print(f"Total: {summary['total']}, Completed: {summary['completed']}, Pending: {summary['pending']}")

        elif choice == "7":
            print("Goodbye!")
            break

        else:
            print("Invalid choice! Try again.")

