from typing import Optional
from fastapi import FastAPI, HTTPException, Response
from pydantic import BaseModel

from repository import TaskRepository

app = FastAPI(title="To-Do API (PostgreSQL + Docker)", version="0.3.0")
repo = TaskRepository()


class TaskCreate(BaseModel):
    title: Optional[str] = None


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    done: Optional[bool] = None


@app.get("/")
def read_root():
    return {
        "name": "To-Do API (PostgreSQL + Docker)",
        "version": "0.3.0",
        "endpoints": [
            "GET /",
            "GET /health",
            "GET /tasks",
            "GET /tasks/{id}",
            "POST /tasks",
            "PUT /tasks/{id}",
            "DELETE /tasks/{id}",
        ],
    }


@app.get("/health")
def health_check():
    return {"status": "ok"}


@app.get("/tasks")
def list_tasks():
    return repo.list_tasks()


@app.get("/tasks/{task_id}")
def get_task(task_id: int):
    task = repo.get_task(task_id)
    if task is None:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return task


@app.post("/tasks", status_code=201)
def create_task(payload: TaskCreate):
    if not payload.title or not payload.title.strip():
        raise HTTPException(status_code=400, detail="Title is required and cannot be empty")
    return repo.create_task(payload.title.strip())


@app.put("/tasks/{task_id}")
def update_task(task_id: int, payload: TaskUpdate):
    if payload.title is None and payload.done is None:
        raise HTTPException(
            status_code=400, detail="Provide at least one field to update: title or done"
        )
    if payload.title is not None and not payload.title.strip():
        raise HTTPException(status_code=400, detail="Title cannot be empty")

    updated = repo.update_task(
        task_id,
        title=payload.title.strip() if payload.title is not None else None,
        done=payload.done,
    )
    if updated is None:
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return updated


@app.delete("/tasks/{task_id}", status_code=204)
def delete_task(task_id: int):
    if not repo.delete_task(task_id):
        raise HTTPException(status_code=404, detail=f"Task with id {task_id} not found")
    return Response(status_code=204)
