from sqlalchemy.orm import Session
from app.models.activity import Activity
from app.utils.response import success

def get_activity_by_user(user_id: int, db: Session):
    activities = db.query(Activity).filter(Activity.user_id == user_id).all()
    return success("Activity data", activities)
