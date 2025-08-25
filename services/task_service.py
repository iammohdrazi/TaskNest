from models import task_model

def create_task(user_id, title, description, deadline=None, priority="Low", tags=None):
    task_model.add_task(user_id, title, description, deadline, priority, tags)
    return "Task added successfully."

def list_tasks(user_id):
    return task_model.get_tasks_by_user(user_id)

def get_task(task_id):
    return task_model.get_task(task_id)

def edit_task(task_id, title, description, deadline, priority, tags):
    task_model.update_task(task_id, title, description, deadline, priority, tags)
    return "Task updated successfully."

def toggle_task(task_id):
    task_model.toggle_task_status(task_id)
    return "Task status toggled."

def remove_task(task_id):
    task_model.delete_task(task_id)
    return "Task deleted successfully."