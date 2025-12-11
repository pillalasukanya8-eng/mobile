from sqlalchemy.orm import Session
from app.models.user import User
from app.utils.jwt_handler import create_token
from app.utils.response import success, error

def login_user(email: str, password: str, db: Session):
    user = db.query(User).filter(User.email == email).first()

    if not user:
        return error("Invalid email")

    token = create_token(user.id)
    return success("Login successful", {"token": token})
