from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.mobile_token import MobileToken   # ✅ FIXED IMPORT
from app.schemas.notification_schema import TokenRegister   # ✅ FIXED IMPORT
router = APIRouter(prefix="/notifications", tags=["Notifications"])

@router.post("/register")
def register_token(data: TokenRegister, db: Session = Depends(get_db)):
    token = MobileToken(
        user_id=data.user_id,
        token=data.token
    )
    db.add(token)
    db.commit()
    return {"message": "Token stored successfully"}

@router.get("/tokens/{user_id}")
def get_tokens(user_id: int, db: Session = Depends(get_db)):
    tokens = db.query(MobileToken).filter(MobileToken.user_id == user_id).all()
    return tokens
