# Full-Stack Todo App

A simple, clean Todo List web application built with **Flask**, **MySQL**, and **Vanilla JavaScript**. It supports creating, reading, updating, and deleting tasks through a custom REST API.

## Features
- **Add Tasks:** Create new tasks and save them directly to a MySQL database.
- **Mark as Done:** Toggle tasks between completed and active states.
- **Edit Tasks:** Update existing task titles.
- **Delete Tasks:** Remove tasks permanently from the database.

## Tech Stack
- **Frontend:** HTML, CSS, JavaScript (Fetch API)
- **Backend:** Python, Flask, Flask-CORS
- **Database:** MySQL

---

## Getting Started

Follow these steps to get the project running locally on your machine.

### 1. Prerequisites
Make sure you have the following installed:
- Python 3.x
- MySQL Server

### 2. Database Setup
Open your MySQL client (MySQL Workbench, terminal, etc.) and run the SQL script included in the repo to create the database and table:

```sql
CREATE DATABASE todo_db;
USE todo_db;

CREATE TABLE IF NOT EXISTS tasks (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(255) NOT NULL,
    done BOOLEAN DEFAULT FALSE
);
```

### 3. Backend Setup
1. Clone the repository and navigate to the project folder:
   ```bash
   git clone <your-repo-url>
   cd <your-repo-folder>
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   # On Windows:
   venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```
3. Install the required Python packages:
   ```bash
   pip install flask flask-cors mysql-connector-python

   ```
4. Open `app.py` and update the `get_db_connection()` function with your MySQL credentials:
   ```python
   host="localhost",
   user="your_mysql_username",
   password="your_mysql_password",
   database="todo_db"
   ```
5. Start the Flask server:
   ```bash
   python app.py
   ```
   The API will start running at `http://127.0.0.1:5000`.

### 4. Frontend Setup
1. Open `script.js` and make sure `API_URL` points to your local Flask server:
   ```javascript
   const API_URL = "http://127.0.0.1:5000/task";
   ```
2. Open `index.html` in your browser (or use the Live Server extension in VS Code) to start managing your tasks.

---

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `GET` | `/task` | Fetch all tasks |
| `POST` | `/task` | Create a new task |
| `PUT` | `/task/<id>` | Update a task's title or status |
| `DELETE` | `/task/<id>` | Delete a task |

## Architecture

![Architecture Diagram](./diagram.png)

