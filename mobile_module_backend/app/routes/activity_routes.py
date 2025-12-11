from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.activity import Activity

router = APIRouter(prefix="/activities", tags=["Activities"])

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.activity import Activity
from app.schemas.activity_schema import ActivityCreate   # ✅ FIX

router = APIRouter(prefix="/activities", tags=["Activities"])

@router.post("/create")
def create_activity(data: ActivityCreate, db: Session = Depends(get_db)):
    activity = Activity(
        user_id=data.user_id,
        app_name=data.app_name,
        website_url=data.website_url,
        active_time=data.active_time,
        idle_time=data.idle_time,
        date=data.date
    )
    db.add(activity)
    db.commit()
    return {"message": "Activity created successfully"}

@router.get("/{user_id}")
def get_activities(user_id: int, db: Session = Depends(get_db)):
    items = db.query(Activity).filter(Activity.user_id == user_id).all()
    return items
