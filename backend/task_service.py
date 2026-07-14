# task_service.py - CRUD operations on tasks using SQLAlchemy

import datetime
from typing import Optional, List
from sqlalchemy.orm import Session
from models import Task
from history_service import log_history


def get_task_by_id(db: Session, task_id: int) -> Optional[Task]:
    """Retrieve a single task by ID."""
    return db.query(Task).filter(Task.id == task_id).first()


def get_tasks(db: Session, status: Optional[str] = None, search: Optional[str] = None) -> List[Task]:
    """Retrieve all tasks, with optional filtering by status and searching by title/description."""
    query = db.query(Task)
    
    if status and status != "All":
        query = query.filter(Task.status == status)
        
    if search:
        search_filter = f"%{search}%"
        query = query.filter(
            (Task.title.ilike(search_filter)) | (Task.description.ilike(search_filter))
        )
        
    return query.order_by(Task.created_at.desc()).all()


def create_task(db: Session, title: str, description: str = "") -> Task:
    """Create a new task and log to history."""
    task = Task(
        title=title,
        description=description,
        status="Pending",
        created_at=datetime.datetime.utcnow(),
        updated_at=datetime.datetime.utcnow(),
    )
    db.add(task)
    db.commit()
    db.refresh(task)
    
    # Log action to history
    log_history(db, task_id=task.id, task_title=task.title, action="Created")
    
    return task


def update_task(db: Session, task_id: int, title: Optional[str] = None, 
                description: Optional[str] = None, status: Optional[str] = None) -> Optional[Task]:
    """Update a task's fields and log to history."""
    task = get_task_by_id(db, task_id)
    if not task:
        return None
        
    if title is not None:
        task.title = title
    if description is not None:
        task.description = description
    if status is not None:
        task.status = status
        
    task.updated_at = datetime.datetime.utcnow()
    db.commit()
    db.refresh(task)
    
    # Log action to history
    log_history(db, task_id=task.id, task_title=task.title, action="Updated")
    
    return task


def complete_task(db: Session, task_id: int) -> Optional[Task]:
    """Mark a task as completed and log to history."""
    task = get_task_by_id(db, task_id)
    if not task:
        return None
        
    task.status = "Completed"
    task.updated_at = datetime.datetime.utcnow()
    db.commit()
    db.refresh(task)
    
    # Log action to history
    log_history(db, task_id=task.id, task_title=task.title, action="Completed")
    
    return task


def delete_task(db: Session, task_id: int) -> bool:
    """Delete a task and log to history."""
    task = get_task_by_id(db, task_id)
    if not task:
        return False
        
    # Log action BEFORE deleting from DB to capture task.id and title
    log_history(db, task_id=task.id, task_title=task.title, action="Deleted")
    
    db.delete(task)
    db.commit()
    return True
