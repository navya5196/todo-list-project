# task_routes.py - API routes for task CRUD operations

from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional, List
import datetime

from database import get_db
import task_service

router = APIRouter(prefix="/tasks", tags=["tasks"])


# ------------------------------------------------------------------
# Pydantic schemas for request validation & response
# ------------------------------------------------------------------

class TaskBase(BaseModel):
    title: str
    description: Optional[str] = ""


class TaskCreate(TaskBase):
    pass


class TaskUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    status: Optional[str] = None


class TaskResponse(TaskBase):
    id: int
    status: str
    created_at: datetime.datetime
    updated_at: datetime.datetime

    class Config:
        from_attributes = True


# ------------------------------------------------------------------
# Endpoints
# ------------------------------------------------------------------

@router.get("", response_model=List[TaskResponse], summary="Retrieve all tasks")
def list_tasks(
    status: Optional[str] = None, 
    search: Optional[str] = None, 
    db: Session = Depends(get_db)
):
    """Retrieve all tasks with optional status and search filtering."""
    return task_service.get_tasks(db, status=status, search=search)


@router.post("", response_model=TaskResponse, status_code=201, summary="Create a new task")
def add_task(payload: TaskCreate, db: Session = Depends(get_db)):
    """Create a task and return the created task."""
    return task_service.create_task(db, title=payload.title, description=payload.description)


@router.put("/{task_id}", response_model=TaskResponse, summary="Update an existing task")
def modify_task(task_id: int, payload: TaskUpdate, db: Session = Depends(get_db)):
    """Update a task's title, description, or status."""
    task = task_service.update_task(
        db, 
        task_id=task_id, 
        title=payload.title, 
        description=payload.description, 
        status=payload.status
    )
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.patch("/{task_id}/complete", response_model=TaskResponse, summary="Mark a task as completed")
def mark_complete(task_id: int, db: Session = Depends(get_db)):
    """Mark a task status as Completed."""
    task = task_service.complete_task(db, task_id=task_id)
    if task is None:
        raise HTTPException(status_code=404, detail="Task not found")
    return task


@router.delete("/{task_id}", status_code=204, summary="Delete a task")
def remove_task(task_id: int, db: Session = Depends(get_db)):
    """Delete a task by ID."""
    success = task_service.delete_task(db, task_id=task_id)
    if not success:
        raise HTTPException(status_code=404, detail="Task not found")
