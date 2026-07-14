# models.py - SQLAlchemy database models

import datetime
from sqlalchemy import Column, Integer, String, DateTime
from database import Base


class Task(Base):
    __tablename__ = "tasks"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, nullable=False)
    description = Column(String, default="")
    status = Column(String, default="Pending")  # "Pending" or "Completed"
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)


class History(Base):
    __tablename__ = "history"

    id = Column(Integer, primary_key=True, index=True)
    task_id = Column(Integer, nullable=True)  # Nullable so we can keep audit records if task is deleted
    task_title = Column(String, nullable=False)  # Store task title directly so we have it even after deletion
    action = Column(String, nullable=False)      # "Created", "Updated", "Completed", "Deleted"
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
