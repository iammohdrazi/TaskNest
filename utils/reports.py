import csv
from models import task_model

def export_tasks_to_csv(user_id, filename="tasks_export.csv"):
    tasks = task_model.get_tasks_by_user(user_id)
    with open(filename, mode='w', newline='', encoding='utf-8') as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "UserID", "Title", "Description", "Deadline", "Priority", "Tags", "Status", "Created At"])
        writer.writerows(tasks)
    return filename