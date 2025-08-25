# TaskNest – Task Management Application

TaskNest is a **lightweight task management web application** built with **Python** and **Flask**.  
It allows users to create, update, complete, and manage tasks efficiently with a simple and intuitive interface.  

---

## Features
- Web-based task management
- Create, edit, complete, and delete tasks
- Lightweight and easy to set up
- CLI version available (`cli_version`) for terminal-based task management
- **Export tasks in JSON, CSV, or TXT formats**

---

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/<your-username>/tasknest.git
cd tasknest
````

### 2. Create and Activate a Virtual Environment

**Linux/macOS**

```bash
python3 -m venv venv
source venv/bin/activate
```

**Windows (Command Prompt)**

```cmd
python -m venv venv
venv\Scripts\activate
```

**Windows (PowerShell)**

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
```

> **Note**
> If PowerShell blocks activation with the message
> `running scripts is disabled on this system`, run:
>
> ```powershell
> Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
> ```
>
> **To exit the virtual environment at any time:**
>
> ```bash
> deactivate
> ```

---

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 4. Initialize the Database (Optional)

The database is automatically created on the first run.
To manually initialize it:

```bash
python db/database.py
```

---

### 5. Run the Application

**Linux/macOS**

```bash
python app.py
# or
python3 app.py
```

**Windows**

```bash
python app.py
```

The application will start locally at:
[http://127.0.0.1:5000](http://127.0.0.1:5000)

---

## Exporting Tasks

You can export your tasks directly from the UI or via links:

* **JSON:** [http://127.0.0.1:5000/export/json](http://127.0.0.1:5000/export/json)
* **CSV:** [http://127.0.0.1:5000/export/csv](http://127.0.0.1:5000/export/csv)
* **TXT:** [http://127.0.0.1:5000/export/txt](http://127.0.0.1:5000/export/txt)

These links are also available as buttons on the main task list page above your tasks table.

---

## CLI Version

A CLI version of TaskNest is also available in the `cli_version` directory.
You can run it from the command line to manage tasks without the web interface.
