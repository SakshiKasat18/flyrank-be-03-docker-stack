# Containerized To-Do REST API (FastAPI + PostgreSQL)

A containerized To-Do REST API built with Python, FastAPI, PostgreSQL, and Docker Compose. The API routes remain unchanged while storage is abstracted behind `TaskRepository` in `repository.py`.

## Setup & Run

1. **Clone the repository:**
   ```bash
   git clone https://github.com/SakshiKasat18/flyrank-be-03-docker-stack.git
   cd flyrank-be-03-docker-stack
   ```

2. **Create your `.env` file from `.env.example`:**
   ```bash
   cp .env.example .env
   ```

3. **Start the full stack:**
   ```bash
   docker compose up --build
   ```

The API will be available at `http://127.0.0.1:8000`, and Swagger UI at `http://127.0.0.1:8000/docs`.

## Endpoints

| Operation | Method | Endpoint | Purpose |
| :--- | :--- | :--- | :--- |
| Root | `GET` | `/` | API name, version, and endpoints |
| Health | `GET` | `/health` | Health check (`{"status": "ok"}`) |
| List | `GET` | `/tasks` | List all tasks |
| Read | `GET` | `/tasks/{id}` | Get a single task by ID |
| Create | `POST` | `/tasks` | Create a new task |
| Update | `PUT` | `/tasks/{id}` | Update a task's `title` and/or `done` |
| Delete | `DELETE` | `/tasks/{id}` | Delete a task |

## Persistence Verification

1. Start the stack with `docker compose up -d --build`.
2. Create a new task:
   ```bash
   curl -X POST http://127.0.0.1:8000/tasks -H "Content-Type: application/json" -d '{"title":"Persist test"}'
   ```
3. Restart both the application and database containers:
   ```bash
   docker compose restart app db
   ```
4. Verify the created task still exists:
   ```bash
   curl http://127.0.0.1:8000/tasks
   ```
   The `Persist test` task is still returned because PostgreSQL data is stored in the named Docker volume `pgdata`.
