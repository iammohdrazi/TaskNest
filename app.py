from flask import Flask, render_template, request, redirect, url_for, flash
from flask_login import LoginManager, UserMixin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
from db.database import init_db
from models import task_model
from services import task_service
from datetime import datetime

import csv
import json
from flask import Response

app = Flask(__name__)
app.secret_key = "change-me-in-production"

# Register a Jinja filter for DD/MM/YYYY formatting
@app.template_filter('ddmmyyyy')
def ddmmyyyy(date_string):
    if not date_string:
        return ""
    try:
        return datetime.strptime(date_string, "%Y-%m-%d").strftime("%d/%m/%Y")
    except Exception:
        return date_string  # fallback if it's already formatted

# Flask-Login setup
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "login"

init_db()

class User(UserMixin):
    def __init__(self, id_, username):
        self.id = str(id_)  # must be str for Flask-Login
        self.username = username

@login_manager.user_loader
def load_user(user_id):
    row = task_model.get_user_by_id(user_id)
    if not row:
        return None
    return User(row[0], row[1])

# --- Auth Routes ---
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == "POST":
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        user_row = task_model.get_user(username)
        if user_row and check_password_hash(user_row[2], password):
            login_user(User(user_row[0], user_row[1]))
            return redirect(url_for('index'))
        flash("Invalid username or password.", "error")
    return render_template('login.html')

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == "POST":
        username = request.form.get('username', '').strip()
        password = request.form.get('password', '')
        if not username or not password:
            flash("Username and password are required.", "error")
            return render_template('register.html')
        try:
            task_model.add_user(username, generate_password_hash(password))
            flash("Account created successfully. Please login.", "info")
            return redirect(url_for('login'))
        except Exception:
            flash("Username already exists.", "error")
    return render_template('register.html')

@app.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('login'))

# --- Task Routes ---
@app.route('/')
@login_required
def index():
    tasks = task_service.list_tasks(current_user.id)
    return render_template('index.html', tasks=tasks)

@app.route('/add', methods=['GET', 'POST'])
@login_required
def add_task():
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        deadline_input = request.form.get('deadline', '').strip()  # DD/MM/YYYY from UI
        deadline = None
        if deadline_input:
            try:
                deadline = datetime.strptime(deadline_input, "%d/%m/%Y").strftime("%Y-%m-%d")
            except ValueError:
                flash("Deadline must be DD/MM/YYYY.", "error")
                return render_template('add_task.html')
        priority = request.form.get('priority', 'Low')
        tags = request.form.get('tags', '').strip()
        task_service.create_task(current_user.id, title, description, deadline, priority, tags)
        return redirect(url_for('index'))
    return render_template('add_task.html')

@app.route('/edit/<int:task_id>', methods=['GET', 'POST'])
@login_required
def edit_task(task_id):
    task = task_service.get_task(task_id)
    if not task:
        flash("Task not found.", "error")
        return redirect(url_for('index'))
    if request.method == 'POST':
        title = request.form.get('title', '').strip()
        description = request.form.get('description', '').strip()
        deadline_input = request.form.get('deadline', '').strip()
        deadline = None
        if deadline_input:
            try:
                deadline = datetime.strptime(deadline_input, "%d/%m/%Y").strftime("%Y-%m-%d")
            except ValueError:
                flash("Deadline must be DD/MM/YYYY.", "error")
                return render_template('edit_task.html', task=task)
        priority = request.form.get('priority', 'Low')
        tags = request.form.get('tags', '').strip()
        task_service.edit_task(task_id, title, description, deadline, priority, tags)
        return redirect(url_for('index'))
    # Pre-fill form date in DD/MM/YYYY
    formatted_deadline = ""
    if task[4]:
        try:
            formatted_deadline = datetime.strptime(task[4], "%Y-%m-%d").strftime("%d/%m/%Y")
        except Exception:
            formatted_deadline = task[4]
    return render_template('edit_task.html', task=task, formatted_deadline=formatted_deadline)

@app.route('/toggle/<int:task_id>')
@login_required
def toggle_task(task_id):
    task_service.toggle_task(task_id)
    return redirect(url_for('index'))

@app.route('/delete/<int:task_id>')
@login_required
def delete_task(task_id):
    task_service.remove_task(task_id)
    return redirect(url_for('index'))


@app.route('/export/<string:filetype>')
@login_required
def export_tasks(filetype):
    tasks = task_service.list_tasks(current_user.id)
    task_list = []
    for t in tasks:
        task_list.append({
            "id": t[0],
            "title": t[2],
            "description": t[3],
            "deadline": t[4],
            "priority": t[5],
            "tags": t[6],
            "completed": t[7]
        })

    if filetype == 'json':
        return Response(
            json.dumps(task_list, indent=4),
            mimetype="application/json",
            headers={"Content-Disposition": "attachment;filename=tasks.json"}
        )
    elif filetype == 'csv':
        output = []
        headers = ["id", "title", "description", "deadline", "priority", "tags", "completed"]
        output.append(','.join(headers))
        for row in task_list:
            output.append(','.join(str(row[h]) if row[h] is not None else "" for h in headers))
        return Response(
            "\n".join(output),
            mimetype="text/csv",
            headers={"Content-Disposition": "attachment;filename=tasks.csv"}
        )
    elif filetype == 'txt':
        lines = []
        for row in task_list:
            lines.append(f"{row['id']} | {row['title']} | {row['description']} | {row['deadline']} | {row['priority']} | {row['tags']} | {'Done' if row['completed'] else 'Pending'}")
        return Response(
            "\n".join(lines),
            mimetype="text/plain",
            headers={"Content-Disposition": "attachment;filename=tasks.txt"}
        )
    else:
        flash("Unsupported export format.", "error")
        return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(debug=True)