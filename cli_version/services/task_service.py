from models import task_model

def create_task(title, description, deadline=None, priority="Low", tags=None):
    task_model.add_task(title, description, deadline, priority, tags)
    return "Task added successfully."

def list_tasks(filter_by=None):
    tasks = task_model.get_tasks(filter_by)
    return tasks

def mark_task_done(task_id):
    task_model.update_task_status(task_id, "completed")
    return "Task marked as completed."

def remove_task(task_id):
    task_model.delete_task(task_id)
    return "Task deleted successfully."

