# history_service.py - CRUD operations on history entries

import datetime
from sqlalchemy.orm import Session
from models import History


def log_history(db: Session, task_id: int, task_title: str, action: str) -> History:
    """Log a task action to the history table."""
    history_entry = History(
        task_id=task_id,
        task_title=task_title,
        action=action,
        timestamp=datetime.datetime.utcnow(),
    )
    db.add(history_entry)
    db.commit()
    db.refresh(history_entry)
    return history_entry


def get_all_history(db: Session):
    """Retrieve all history records, ordered by latest timestamp."""
    return db.query(History).order_by(History.timestamp.desc()).all()
