from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.services.monitoring_service import get_activity_by_user
from app.core.database import get_db

router = APIRouter(prefix="/monitoring", tags=["Monitoring"])

@router.get("/activity/{user_id}")
def get_user_activity(user_id: int, db: Session = Depends(get_db)):
    return get_activity_by_user(user_id, db)
