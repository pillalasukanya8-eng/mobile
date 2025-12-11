from sqlalchemy.orm import Session
from app.models.productivity import Productivity
from app.utils.response import success

def get_dashboard_stats(user_id: int, db: Session):
    scores = db.query(Productivity).filter(Productivity.user_id == user_id).all()
    return success("Dashboard stats", scores)
