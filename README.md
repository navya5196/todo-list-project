# Todo List Project

A full-stack todo application built with **FastAPI** (backend) and **Streamlit** (frontend), using **SQLite** as the persistent data store.

---

## Project Structure

```
Todo-List-Project/
│
├── frontend/
│   ├── app.py            # Streamlit entry point (multi-page nav)
│   ├── task_page.py      # Task management UI
│   ├── history_page.py   # Audit / history UI
│   └── utils.py          # API wrappers & display helpers
│
├── backend/
│   ├── main.py           # FastAPI app entry point
│   ├── database.py       # SQLite connection & schema init
│   ├── task_service.py   # CRUD business logic for tasks
│   ├── history_service.py# History / audit log logic
│   ├── models.py         # Data models (Task, HistoryEntry)
│   └── routers/          # API Route Handlers
│       ├── task_routes.py
│       └── history_routes.py
│
├── database/
│   └── todo.db           # SQLite database file (auto-created)
│
├── requirements.txt
└── README.md
```

---

## Features

- ✅ Create, read, update, and delete tasks
- 🔴🟡🟢 Priority levels (high / medium / low)
- 📅 Optional due dates
- ✔ Mark tasks as completed
- 📜 Full audit history for every task action
- 🔍 Filter tasks by status (active / completed)

---

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Start the backend

```bash
cd backend
uvicorn main:app --reload --port 8000
```

The API will be available at <http://localhost:8000>.  
Interactive docs: <http://localhost:8000/docs>

### 3. Start the frontend

Open a **second terminal**:

```bash
cd frontend
streamlit run app.py
```

The UI will open automatically at <http://localhost:8501>.

---

## API Endpoints

| Method | Endpoint                     | Description                  |
|--------|------------------------------|------------------------------|
| GET    | `/tasks`                     | List all tasks               |
| GET    | `/tasks?completed=true`      | Filter by completion status  |
| POST   | `/tasks`                     | Create a new task            |
| GET    | `/tasks/{id}`                | Get a single task            |
| PUT    | `/tasks/{id}`                | Update a task                |
| PATCH  | `/tasks/{id}/complete`       | Mark task as completed       |
| DELETE | `/tasks/{id}`                | Delete a task                |
| GET    | `/history`                   | List all history entries     |
| GET    | `/history/{task_id}`         | History for a specific task  |
| DELETE | `/history`                   | Clear all history            |

---

## Tech Stack

| Layer    | Technology         |
|----------|--------------------|
| Backend  | FastAPI + Uvicorn  |
| Frontend | Streamlit          |
| Database | SQLite (via stdlib)|
| HTTP     | requests           |

---

## Development Notes

- The database file is stored at `database/todo.db` and is created automatically on first run.
- Foreign-key constraints are enforced; deleting a task cascades to its history entries.
- All timestamps are stored in UTC ISO-8601 format.
