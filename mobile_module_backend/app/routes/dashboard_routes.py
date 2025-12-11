from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.dashboard_service import get_dashboard_stats
from app.core.database import get_db

router = APIRouter(prefix="/dashboard", tags=["Dashboard"])

@router.get("/{user_id}")
def user_dashboard(user_id: int, db: Session = Depends(get_db)):
    return get_dashboard_stats(user_id, db)
