from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.productivity import Productivity
from app.schemas.productivity_schema import ProductivityCreate

router = APIRouter(prefix="/productivity", tags=["Productivity"])

@router.post("/add")
def add_productivity(data: ProductivityCreate, db: Session = Depends(get_db)):
    record = Productivity(
        user_id=data.user_id,
        score=data.score,
        date=data.date
    )
    db.add(record)
    db.commit()
    return {"message": "Productivity added"}

@router.get("/{user_id}")
def get_productivity(user_id: int, db: Session = Depends(get_db)):
    records = db.query(Productivity).filter(Productivity.user_id == user_id).all()
    return records
