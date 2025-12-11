from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import get_db
from app.models.user import User   # FIXED

router = APIRouter(prefix="/auth", tags=["Authentication"])

@router.get("/create-test-user")
def create_test_user(db: Session = Depends(get_db)):
    # Check if user already exists
    existing = db.query(User).filter(User.email == "admin@example.com").first()
    if existing:
        return {"message": "User already exists", "user_id": existing.id}

    user = User(
        name="Admin",
        email="admin@example.com",
        password="123456",
        role="employee"
    )
    db.add(user)
    db.commit()
    return {"message": "Test user created"}
