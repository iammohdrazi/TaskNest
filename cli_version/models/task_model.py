from db.database import get_connection

def add_task(title, description, deadline=None, priority="Low", tags=None):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        INSERT INTO tasks (title, description, deadline, priority, tags) 
        VALUES (?, ?, ?, ?, ?)""", 
        (title, description, deadline, priority, tags))
    conn.commit()
    conn.close()

def get_tasks(filter_by=None):
    conn = get_connection()
    cursor = conn.cursor()
    query = "SELECT * FROM tasks"
    if filter_by:
        query += f" WHERE {filter_by}"
    cursor.execute(query)
    rows = cursor.fetchall()
    conn.close()
    return rows

def update_task_status(task_id, status):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET status = ? WHERE id = ?", (status, task_id))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

