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
   git clone https://github.com/Varun111102/Todo-List-Flask-Rest-API.git
   cd Todo-List-Flask-Rest-API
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

```mermaid
flowchart TD
  subgraph group_frontend["Frontend"]
    node_frontend_page["Todo Page<br/>[index.html]"]
    node_task_client["Task Client<br/>[script.js]"]
  end

  subgraph group_backend["Backend API"]
    node_flask_api["Flask REST API<br/>[app.py]"]
    node_db_connection["DB Connection<br/>[app.py]"]
  end

  subgraph group_data["Data Store"]
    node_mysql_db[("MySQL Tasks DB<br/>[schema.sql]")]
  end

  node_user(("Browser User"))

  node_user -->|"opens page"| node_frontend_page
  node_frontend_page -.->|"loads scripts"| node_task_client
  node_task_client -->|"renders tasks"| node_frontend_page
  node_task_client -->|"fetch REST API"| node_flask_api
  node_flask_api -->|"obtains connection"| node_db_connection
  node_db_connection -->|"connects database"| node_mysql_db
  node_flask_api -->|"executes SQL"| node_mysql_db

  click node_frontend_page "https://github.com/Varun111102/Todo-List-Flask-Rest-API/blob/main/index.html"
  click node_task_client "https://github.com/Varun111102/Todo-List-Flask-Rest-API/blob/main/script.js"
  click node_flask_api "https://github.com/Varun111102/Todo-List-Flask-Rest-API/blob/main/app.py"
  click node_db_connection "https://github.com/Varun111102/Todo-List-Flask-Rest-API/blob/main/app.py"
  click node_mysql_db "https://github.com/Varun111102/Todo-List-Flask-Rest-API/blob/main/schema.sql"

  classDef toneBlue fill:#dbeafe,stroke:#2563eb,stroke-width:1.5px,color:#172554
  classDef toneAmber fill:#fef3c7,stroke:#d97706,stroke-width:1.5px,color:#78350f
  classDef toneMint fill:#dcfce7,stroke:#16a34a,stroke-width:1.5px,color:#14532d
  class node_frontend_page,node_task_client,node_user toneBlue
  class node_flask_api,node_db_connection toneAmber
  class node_mysql_db toneMint
```


