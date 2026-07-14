# history_routes.py - API routes for retrieving history entries

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import List, Optional
import datetime

from database import get_db
import history_service

router = APIRouter(prefix="/history", tags=["history"])


# ------------------------------------------------------------------
# Pydantic schemas for history response
# ------------------------------------------------------------------

class HistoryResponse(BaseModel):
    id: int
    task_id: Optional[int]
    task_title: str
    action: str
    timestamp: datetime.datetime

    class Config:
        from_attributes = True


# ------------------------------------------------------------------
# Endpoints
# ------------------------------------------------------------------

@router.get("", response_model=List[HistoryResponse], summary="Retrieve task history")
def list_history(db: Session = Depends(get_db)):
    """Retrieve all logged task history entries, sorted by latest action first."""
    return history_service.get_all_history(db)
