import csv
from models import task_model

def export_tasks_to_csv(filename="tasks_export.csv"):
    tasks = task_model.get_tasks()
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Title", "Description", "Deadline", "Priority", "Tags", "Status", "Created At"])
        writer.writerows(tasks)
    return f"Tasks exported to {filename}"

def task_summary():
    tasks = task_model.get_tasks()
    total = len(tasks)
    completed = len([t for t in tasks if t[6] == "completed"])
    pending = total - completed
    return {
        "total": total,
        "completed": completed,
        "pending": pending
    }

